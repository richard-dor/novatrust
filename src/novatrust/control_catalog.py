"""Validate synthetic control contracts. No source acquisition or assessment."""

import argparse
import json
import re
import sys
from dataclasses import dataclass
from datetime import datetime
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
from urllib.parse import urlsplit

from jsonschema import ValidationError

from .blueprint import APPROVED, validate_blueprint
from .contracts import DATA, invalid_constant, load, unique, validate
from .control_schema import CATALOG, RECORDS
from .core import CHECKS

SAMPLE = DATA / "control-contracts.v1.json"
MAX_BYTES = 2_000_000
MAX_DEPTH = 20
MAX_RECORDS = 1000
BASIS = {
    "applicable": {"internal", "legal"},
    "contractual": {"contract"},
    "adopted": {"adopted"},
}


# Declarative references only. No imports or procedure dispatch from input.
@dataclass(frozen=True)
class ProcedureBinding:
    objective: str
    statement: str
    subject: str
    evidence: str


REGISTERED = {
    "STORAGE_PRIVATE_V1": ProcedureBinding(
        objective="OBJ_STORAGE@1",
        statement="Deny anonymous read access to stored assurance evidence.",
        subject=CHECKS["private"][0],
        evidence="EFFECTIVE_PUBLIC_READ_BOOLEAN_V1",
    )
}


class Invalid(ValueError):
    """Only trusted field paths and fixed diagnostics belong here."""


def check(condition, path, code):
    if not condition:
        raise Invalid(f"{path}: {code}")


def read_catalog(path):
    with path.open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    check(len(raw) <= MAX_BYTES, "$", "byte_limit")
    try:
        return json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=unique,
            parse_constant=invalid_constant,
            parse_float=invalid_constant,
        )
    except (ValueError, RecursionError):
        raise Invalid("$: invalid_json_or_number") from None


def structure(data):
    stack = [(data, 1)]
    while stack:
        value, depth = stack.pop()
        check(depth <= MAX_DEPTH, "$", "depth_limit")
        if isinstance(value, (dict, list)):
            children = value.values() if isinstance(value, dict) else value
            stack.extend((v, depth + 1) for v in children)
        elif isinstance(value, str):
            check(
                not any(0xD800 <= ord(c) <= 0xDFFF for c in value),
                "$",
                "invalid_unicode",
            )
        else:
            check(value is None or type(value) in (int, bool), "$", "invalid_type")
    try:
        validate(CATALOG, data)
    except ValidationError as error:
        # Closed object schemas only traverse known keys. Never echo values.
        raise Invalid(f"{error.json_path}: schema_{error.validator}") from None
    check(0 < sum(len(data[k]) for k in RECORDS) <= MAX_RECORDS, "$", "record_count")


def index(data):
    structure(data)
    tables = {kind: {} for kind in RECORDS}
    identities = {}
    for kind, table in tables.items():
        for i, row in enumerate(data[kind]):
            path = f"$.{kind}[{i}]"
            key = row["id"]
            ref = f"{key}@{row['revision']}"
            check(
                identities.setdefault(key, kind) == kind and ref not in table,
                path,
                "duplicate_identity",
            )
            table[ref] = row
        for i, row in enumerate(data[kind]):
            if row["revision"] > 1:
                prev = table.get(f"{row['id']}@{row['revision'] - 1}")
                check(
                    prev and prev["lifecycle"] != "retired",
                    f"$.{kind}[{i}]",
                    "invalid_history",
                )
    return tables


def source_rules(row, path):
    try:
        url = urlsplit(row["url"])
        valid = (
            url.hostname
            and re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", url.hostname)
            and url.username is None
            and url.password is None
            and (url.port is None or url.port > 0)
        )
    except ValueError:
        valid = False
    check(valid, path + ".url", "invalid_url")
    if row["kind"] == "fictional":
        check(url.hostname.endswith(".example"), path + ".url", "fictional_domain")
    check(row["acquired"] == (row["sha256"] is not None), path, "acquisition_digest")


def mapping_rules(row, path):
    reviewed = row["review"] == "reviewed"
    check(
        reviewed == (row["reviewer"] is not None) == (row["reviewed_at"] is not None),
        path,
        "review_metadata",
    )
    if reviewed:
        check(
            row["relation"] != "unspecified" and row["lifecycle"] != "draft",
            path,
            "unreviewed_relation",
        )
        try:
            datetime.fromisoformat(row["reviewed_at"])
        except ValueError:
            raise Invalid(path + ".reviewed_at: invalid_timestamp") from None
    if row["relation"] == "unspecified":
        check(row["origin"] == "external", path, "missing_import_provenance")
    if row["origin"] == "external":
        check(row["upstream_value"] is not None, path, "missing_upstream_value")


def check_applicability(row, path, resolve, determinations):
    scope = row["scope"]
    req = resolve("requirements", row["requirement"])
    source = resolve("sources", req["source"])
    identity = (row["requirement"], scope, row["effective"])
    check(
        determinations.setdefault(identity, row["id"]) == row["id"],
        path,
        "duplicate_determination",
    )
    check(scope in req["scope"], path, "requirement_scope")
    check(
        row["basis"] in BASIS.get(row["state"], {row["basis"]}),
        path,
        "unsupported_basis",
    )
    if row["basis"] in ("legal", "contract"):
        expected = "law" if row["basis"] == "legal" else "contract"
        check(source["kind"] == expected, path, "unsupported_source")
    check(
        row["effective"] >= source["retrieved"],
        path,
        "premature_determination",
    )


def check_objectives(row, path, resolve):
    if row["origin"] == "original":
        check(
            row["statement"]
            and row["external_reference"] is None
            and row["authorization"] is None,
            path,
            "original_content",
        )
    else:
        check(
            row["statement"] is None and row["authorization"],
            path,
            "external_authorization",
        )
        req = resolve("requirements", row["external_reference"])
        check(set(row["scope"]) <= set(req["scope"]), path, "external_scope")


def check_mappings(row, path, resolve):
    objective = resolve("objectives", row["focal"])
    req = resolve("requirements", row["target"])
    mapping_rules(row, path)
    if row["review"] == "reviewed":
        check(
            row["reviewed_at"][:10] >= resolve("sources", req["source"])["retrieved"],
            path,
            "premature_review",
        )
    if row["relation"] != "no_relationship":
        check(
            set(objective["scope"]).intersection(req["scope"]),
            path,
            "disjoint_mapping",
        )


def check_implementations(row, path, resolve, dependencies):
    active = row["lifecycle"] == "active"
    scope = row["scope"]
    objective = resolve("objectives", row["objective"])
    decision = resolve("applicability", row["applicability"])
    mapping = resolve("mappings", row["mapping"])
    check(
        mapping["focal"] == row["objective"]
        and mapping["target"] == decision["requirement"],
        path,
        "mapping_mismatch",
    )
    check(
        not active
        or (
            mapping["review"] == "reviewed"
            and mapping["relation"] not in ("no_relationship", "unspecified")
            and mapping["reviewed_at"][:10] <= row["effective"]
        ),
        path,
        "unsupported_mapping",
    )
    check(
        scope in objective["scope"] and scope == decision["scope"],
        path,
        "scope_mismatch",
    )
    check(
        not active or decision["state"] in BASIS,
        path,
        "unresolved_applicability",
    )
    check(
        row["effective"] >= decision["effective"]
        and (row["expires"] is None or row["expires"] > row["effective"]),
        path,
        "invalid_interval",
    )
    check(
        len({p["name"] for p in row["parameters"]}) == len(row["parameters"]),
        path,
        "duplicate_parameter",
    )
    edges = set(row["dependencies"])
    if row["inherits"]:
        parent = resolve("implementations", row["inherits"])
        check(
            parent["objective"] == row["objective"],
            path,
            "inheritance_mismatch",
        )
        edges.add(row["inherits"])
    for edge in edges:
        resolve("implementations", edge)
    dependencies[f"{row['id']}@{row['revision']}"] = edges


def check_procedures(row, path, resolve):
    impl = resolve("implementations", row["implementation"])
    objective = resolve("objectives", impl["objective"])
    check(row["subject"] == impl["scope"], path, "subject_mismatch")
    mode = row["mode"]
    check(mode == objective["mode"], path, "assessment_mode")
    check(bool(row["steps"]) == (mode != "automated"), path, "human_steps")
    check(
        (row["code"] is not None) == (mode != "manual"),
        path,
        "code_required",
    )
    if row["code"]:
        binding = REGISTERED.get(row["code"])
        check(binding is not None, path, "unregistered_code")
        check(
            impl["objective"] == binding.objective
            and objective["statement"] == binding.statement,
            path,
            "procedure_objective",
        )
        check(row["subject"] == binding.subject, path, "procedure_scope")
        check(row["evidence_contract"] == binding.evidence, path, "procedure_evidence")


def check_current(tables, links, paths, previous_refs):
    """Follow pinned edges from current consumers, including superseded intermediates."""
    latest = {}
    for table in tables.values():
        for row in table.values():
            if row["lifecycle"] == "draft":
                continue
            key = row["id"]
            if key not in latest or row["revision"] > latest[key]["revision"]:
                latest[key] = row

    retired = {key for key, row in latest.items() if row["lifecycle"] == "retired"}
    pending = []
    for table in tables.values():
        for ref, row in table.items():
            if row["lifecycle"] != "active":
                continue
            new = previous_refs is not None and ref not in previous_refs
            if new or row is latest[row["id"]]:
                pending.append(ref)

    seen = set()
    while pending:
        consumer = pending.pop()
        if consumer in seen:
            continue
        seen.add(consumer)
        for target in sorted(links[consumer]):
            check(
                target.partition("@")[0] not in retired,
                paths[consumer],
                "retired_reference",
            )
            pending.append(target)


def validate_catalog(data, previous=None, *, export=False, historical=False):
    check(not (historical and export), "$", "historical_export_denied")
    tables = index(data)
    previous_refs = None
    if previous is not None:
        validate_catalog(previous, historical=True)
        previous_refs = set()
        for kind in RECORDS:
            for i, old in enumerate(previous[kind]):
                ref = f"{old['id']}@{old['revision']}"
                check(
                    tables[kind].get(ref) == old, f"$.{kind}[{i}]", "immutable_revision"
                )
                previous_refs.add(ref)
    blueprint = load(APPROVED)
    validate_blueprint(blueprint)
    people = {p["id"] for p in blueprint["anchor_people"] if p["active"]}
    scopes = {
        s["id"]
        for s in blueprint["systems"]
        + blueprint["commercial_model"]["business_services"]
    }
    links = {}
    paths = {}
    dependencies = {}
    public = True
    editions = {}
    native_ids = {}
    determinations = {}
    for kind in RECORDS:
        for i, row in enumerate(data[kind]):
            path = f"$.{kind}[{i}]"
            active = row["lifecycle"] == "active"
            public &= row["rights"] == "original_public" and row["origin"] == "original"
            for field in ("owner", "reviewer"):
                if row.get(field) is not None:
                    check(
                        row[field] in people,
                        path + "." + field,
                        "inactive_or_unknown_person",
                    )
            scope = row.get("scope", [])
            check(
                set(scope if isinstance(scope, list) else [scope]) <= scopes,
                path + ".scope",
                "unknown_scope",
            )

            consumer = f"{row['id']}@{row['revision']}"
            paths[consumer] = path
            links[consumer] = set()

            def resolve(target, ref, path=path, active=active, edges=links[consumer]):
                linked = tables[target].get(ref)
                check(linked is not None, path, "unresolved_" + target)
                check(
                    not active or linked["lifecycle"] == "active",
                    path,
                    "inactive_reference",
                )
                edges.add(ref)
                return linked

            if kind == "sources":
                source_rules(row, path)
                edition = (row["publisher"], row["title"], row["edition"])
                check(
                    editions.setdefault(edition, row["id"]) == row["id"],
                    path,
                    "duplicate_edition",
                )
                public &= row["kind"] == "fictional"
            elif kind == "requirements":
                resolve("sources", row["source"])
                identity = (row["source"], row["native"])
                check(
                    native_ids.setdefault(identity, row["id"]) == row["id"],
                    path,
                    "duplicate_native_reference",
                )
                check(
                    row["local_text"] is None or row["rights"] != "original_public",
                    path,
                    "local_text_rights",
                )
            elif kind == "applicability":
                check_applicability(row, path, resolve, determinations)
            elif kind == "objectives":
                check_objectives(row, path, resolve)
            elif kind == "mappings":
                check_mappings(row, path, resolve)
                public &= row["upstream_value"] is None
            elif kind == "implementations":
                check_implementations(row, path, resolve, dependencies)
            elif kind == "procedures":
                check_procedures(row, path, resolve)
    try:
        TopologicalSorter(dependencies).prepare()
    except CycleError:
        raise Invalid("$.implementations: dependency_cycle") from None
    if historical:
        return {"status": "history_valid", "version": "1.0"}
    check_current(tables, links, paths, previous_refs)
    if not export:
        return {"status": "valid", "version": "1.0"}
    check(public, "$", "export_denied")
    return {
        "version": "1.0",
        "status": "valid",
        "records": {k: len(v) for k, v in tables.items()},
        "objective_ids": len({r["id"] for r in data["objectives"]}),
        "reviewed_mappings": sum(r["review"] == "reviewed" for r in data["mappings"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=SAMPLE)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--schema", action="store_true")
    parser.add_argument(
        "--historical",
        action="store_true",
        help="Check pinned records without current eligibility",
    )
    parser.add_argument("--export-summary", action="store_true")
    args = parser.parse_args()
    if args.schema:
        print(json.dumps(CATALOG, sort_keys=True))
        return
    try:
        previous = None
        if args.previous:
            previous = read_catalog(args.previous)
            check(previous is not None, "$", "invalid_previous")
        summary = validate_catalog(
            read_catalog(args.input),
            previous,
            export=args.export_summary,
            historical=args.historical,
        )
    except (Invalid, OSError) as error:
        diagnostic = str(error) if isinstance(error, Invalid) else "$: input_error"
        print(json.dumps({"status": "invalid", "error": diagnostic}), file=sys.stderr)
        return 2
    print(json.dumps(summary, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

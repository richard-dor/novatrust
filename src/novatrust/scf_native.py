"""Bounded, local-only SCF 2026.4 reference staging. No B1 promotion."""

import json
import math
from collections import Counter

from .contracts import invalid_constant, unique

RELEASE = "2026.4"
SCHEMA = "2.0.0"
MAX_DEPTH = 32
MAX_LIST = 20000
MAX_STRING = 131072
MAX_RECORDS = 20000
MAX_NODES = 2500000
MAX_FANOUT = 4096
MAX_REFERENCES = 300000
KEYS = {
    "domains": "identifier",
    "authoritative_sources": "focal_document_identifier",
    "controls": "scf_id",
    "assessment_objectives": "ao_id",
    "evidence_request_list": "erl_id",
}


class Rejected(ValueError):
    """Only constant, content-free diagnostic codes may leave this boundary."""


def require(condition, code):
    if not condition:
        raise Rejected(code)


def decode(raw):
    # Limit structural tokens before building the object graph.
    quoted = escaped = False
    depth = tokens = 0
    for byte in raw:
        if quoted:
            if escaped:
                escaped = False
            elif byte == 92:
                escaped = True
            elif byte == 34:
                quoted = False
        elif byte == 34:
            quoted = True
        elif byte in b"[{":
            depth += 1
            require(depth <= MAX_DEPTH, "depth_limit")
            tokens += 1
        elif byte in b"]}":
            depth -= 1
        elif byte == 44:
            tokens += 1
        if tokens > MAX_NODES:
            raise Rejected("node_limit")
    try:
        data = json.loads(
            raw.decode("utf-8-sig"),
            object_pairs_hook=unique,
            parse_constant=invalid_constant,
        )
    except (ValueError, RecursionError):
        raise Rejected("invalid_json") from None

    def visit(value):
        if isinstance(value, dict):
            require(len(value) <= MAX_LIST, "object_limit")
            for key, item in value.items():
                visit(key)
                visit(item)
        elif isinstance(value, list):
            require(len(value) <= MAX_LIST, "list_limit")
            for item in value:
                visit(item)
        elif isinstance(value, str):
            require(len(value) <= MAX_STRING, "field_limit")
            try:
                value.encode()
            except UnicodeError:
                raise Rejected("invalid_unicode") from None
        elif isinstance(value, float):
            require(math.isfinite(value), "invalid_number")

    visit(data)
    require(isinstance(data, dict), "object_required")
    return data


def text(value):
    require(isinstance(value, str) and value.strip(), "string_required")
    return value


def array(value, limit=None):
    require(isinstance(value, list), "array_required")
    require(len(value) <= (limit or MAX_FANOUT), "fanout_limit")
    return value


def fields(row, *names):
    require(isinstance(row, dict) and all(k in row for k in names), "missing_field")


def references(values, registry):
    for value in array(values):
        require(text(value) in registry, "dangling_reference")


def registry(data):
    fields(data, "metadata", "compensating_controls", *KEYS)
    fields(data["metadata"], "schema_version")
    require(data["metadata"]["schema_version"] == SCHEMA, "schema_version")
    require(
        array(data["compensating_controls"]) == [], "unsupported_compensating_records"
    )
    total = 0
    tables = {}
    for group, key in KEYS.items():
        rows = array(data[group], MAX_LIST)
        total += len(rows)
        require(rows and total <= MAX_RECORDS, "record_limit")
        table = {}
        for row in rows:
            fields(row, key)
            identity = text(row[key])
            require(identity not in table, "duplicate_id")
            table[identity] = row
        tables[group] = table
    return tables


def annotation_ids(mapping):
    # Annotation references have no authoritative source binding.
    if mapping["ids"] is not None:
        for native in array(mapping["ids"]):
            text(native)


def stage(data, release_field):
    tables = registry(data)
    require(data["metadata"].get(release_field) == RELEASE, "release")
    controls = tables["controls"]
    sources = tables["authoritative_sources"]
    for source in sources.values():
        fields(source, "focal_document_title")
        require(
            source["focal_document_title"] is None
            or isinstance(source["focal_document_title"], str),
            "source_title",
        )
    for request in tables["evidence_request_list"].values():
        fields(request, "scf_control_ids", "artifact", "description")
        require(
            request["artifact"] is None and request["description"] is None,
            "request_shape",
        )
        references(request["scf_control_ids"], controls)

    annotations = []
    occurrences = []
    counts = Counter()
    populations = {}
    for i, control in enumerate(data["controls"]):
        fields(
            control,
            "scf_domain_identifier",
            "scf_control_name",
            "description",
            "control_question",
            "mappings",
            "erl_references",
            "cmm_levels",
            "risk_ids",
            "threat_ids",
        )
        cid = control["scf_id"]
        require(
            text(control["scf_domain_identifier"]) in tables["domains"],
            "domain_reference",
        )
        text(control["scf_control_name"])
        text(control["description"])
        require(isinstance(control["control_question"], str), "question_type")
        require(isinstance(control["cmm_levels"], (list, dict)), "maturity_type")
        for name in ("risk_ids", "threat_ids"):
            for value in array(control[name]):
                text(value)
        references(control["erl_references"], tables["evidence_request_list"])
        fanout = 0
        for j, mapping in enumerate(array(control["mappings"])):
            counts["raw_mapping_objects"] += 1
            require(counts["raw_mapping_objects"] <= MAX_REFERENCES, "mapping_limit")
            fields(
                mapping,
                "framework",
                "focal_document_identifier",
                "focal_document_name",
                "ids",
            )
            text(mapping["framework"])
            require(
                mapping["focal_document_name"] is None
                or isinstance(mapping["focal_document_name"], str),
                "mapping_name",
            )
            pointer = f"/controls/{i}/mappings/{j}"
            source = mapping["focal_document_identifier"]
            if source is None:
                annotation_ids(mapping)
                counts["unlinked_mapping_objects"] += 1
                annotations.append(
                    {
                        "pointer": pointer,
                        "reason": "unlinked",
                        "control": cid,
                        "rights": "unknown",
                    }
                )
                continue
            require(text(source) in sources, "unknown_source")
            counts["source_linked_mapping_objects"] += 1
            ids = array(mapping["ids"])
            fanout += len(ids)
            require(
                fanout <= MAX_FANOUT and len(occurrences) + len(ids) <= MAX_REFERENCES,
                "reference_limit",
            )
            if ids:
                populations.setdefault(source, set()).add(cid)
            for ordinal, native in enumerate(ids):
                occurrences.append(
                    {
                        "pointer": f"{pointer}/ids/{ordinal}",
                        "ordinal": ordinal,
                        "control": cid,
                        "reference": [RELEASE, source, text(native)],
                        "rights": "restricted_local",
                        "review": "unreviewed",
                    }
                )
    for i, objective in enumerate(data["assessment_objectives"]):
        fields(
            objective,
            "scf_id",
            "mappings",
            "procedure",
            "expected_result",
            "rigor",
            "parameter",
        )
        require(text(objective["scf_id"]) in controls, "objective_parent")
        require(
            all(
                objective[k] is None
                for k in ("procedure", "expected_result", "rigor", "parameter")
            ),
            "objective_shape",
        )
        for j, mapping in enumerate(array(objective["mappings"])):
            fields(mapping, "framework", "ids")
            text(mapping["framework"])
            annotation_ids(mapping)
            require(len(annotations) < MAX_REFERENCES, "annotation_limit")
            annotations.append(
                {
                    "pointer": f"/assessment_objectives/{i}/mappings/{j}",
                    "reason": "unverified_objective",
                    "objective": objective["ao_id"],
                    "rights": "unknown",
                }
            )
    counts.update(
        controls=len(controls),
        domains=len(tables["domains"]),
        sources=len(sources),
        assessment_objectives=len(tables["assessment_objectives"]),
        evidence_requests=len(tables["evidence_request_list"]),
        source_linked_reference_entries=len(occurrences),
    )
    for k in (
        "raw_mapping_objects",
        "source_linked_mapping_objects",
        "unlinked_mapping_objects",
    ):
        counts.setdefault(k, 0)
    store = {
        "release": RELEASE,
        "schema_version": SCHEMA,
        "rights": "restricted_local",
        "native": data,
        "source_index": {
            group: {row[key]: f"/{group}/{i}" for i, row in enumerate(data[group])}
            for group, key in KEYS.items()
        },
        "occurrences": occurrences,
        "annotations": annotations,
    }
    return store, dict(counts), tables, populations

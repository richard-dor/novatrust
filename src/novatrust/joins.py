"""Offline human access reconciliation over three synthetic source projections."""

import json
from hashlib import sha256
from operator import itemgetter
from collections import Counter, defaultdict

from .contracts import BOOL, DATA, load, record, validate
from .control_schema import ID, choice, optional
from .core import AS_OF, verify


def export(row):
    return record(
        date={"const": AS_OF.isoformat()},
        count={"type": "integer", "minimum": 1, "maximum": 1000},
        rows={"type": "array", "maxItems": 1000, "items": row},
    )


SOURCES = record(
    idp=export(record(subject=ID, employee=ID, enabled=BOOL, mfa=optional(BOOL))),
    github=export(record(repository=ID, login=ID, subject=ID, permission=choice("admin read"))),
    aws=export(record(account=ID, principal=ID, subject=ID, role=choice("administrator reader"))),
)


def normalize(sources):
    validate(SOURCES, sources)
    for source in sources.values():
        if len(source["rows"]) != source["count"]:
            raise ValueError("source count mismatch")
    directory = {row["subject"]: row for row in sources["idp"]["rows"]}
    if len(directory) != sources["idp"]["count"]:
        raise ValueError("duplicate directory subject")
    grants = {}
    logins = {}
    for row in sources["github"]["rows"]:
        if logins.setdefault(row["login"], row["subject"]) != row["subject"]:
            raise ValueError("conflicting login binding")
        key = ("github", row["repository"], row["login"])
        grants[key] = (row["subject"], row["permission"] == "admin")
    for row in sources["aws"]["rows"]:
        key = ("aws", row["account"], row["principal"])
        grants[key] = (row["subject"], row["role"] == "administrator")
    if len(grants) != sources["github"]["count"] + sources["aws"]["count"]:
        raise ValueError("duplicate grant")
    return directory, grants


def outcome(value):
    return "UNKNOWN" if value is None else ("PASS" if value else "FAIL")


def source_digests(sources, people):
    projections = {"hr": people}
    keys = {"idp": ("subject",), "aws": ("account", "principal"),
            "github": ("repository", "login")}
    for name, fields in keys.items():
        source = sources[name]
        projections[name] = source | {"rows": sorted(source["rows"], key=itemgetter(*fields))}
    digests = {}
    for name, value in projections.items():
        raw = json.dumps([name, value], sort_keys=True, separators=(",", ":")).encode()
        digests[name] = sha256(raw).hexdigest()
    return digests


def report(sources, *, expected=None):
    directory, grants = normalize(sources)
    hr = load(DATA / "orion.json")
    verify(hr, load(DATA / "catalog.json"))
    people = hr["people"]
    digests = source_digests(sources, people)
    if expected is not None:
        if not isinstance(expected, dict) or expected.keys() != digests.keys():
            raise ValueError("incomplete or unexpected source manifest")
        for name, value in digests.items():
            if expected[name] != value:
                raise ValueError(f"source mismatch for {name}")
    admin_sources = defaultdict(set)
    unresolved = set()
    for (provider, _, _), (subject, admin) in grants.items():
        if admin:
            person = directory.get(subject, {}).get("employee")
            if person in people:
                admin_sources[person].add(provider)
            else:
                unresolved.add(provider)
    rows = []
    counts = Counter()
    for (provider, asset, account), (subject, admin) in sorted(grants.items()):
        user = directory.get(subject, {})
        person = user.get("employee")
        checks = {
            "owner_resolves": outcome(person in people),
            "employed": outcome(people.get(person, {}).get("active")),
            "directory_enabled": outcome(user.get("enabled")),
        }
        if admin:
            checks["admin_mfa"] = outcome(user.get("mfa"))
            separated = None
            if person in people:
                if len(admin_sources[person]) > 1:
                    separated = False
                elif not unresolved - {provider}:
                    separated = True
            checks["separate_admins"] = outcome(separated)
        counts.update(checks.values())
        rows.append(dict(provider=provider, asset=asset, account=account,
                         subject=subject, person=person, admin=admin, checks=checks))
    return {"synthetic": True, "as_of": AS_OF.isoformat(),
            "source_digests": digests, "manifest_checked": expected is not None,
            "population": {name: sources[name]["count"] for name in sorted(sources)},
            "assets": len({key[:2] for key in grants}), "counts": dict(counts), "rows": rows}


if __name__ == "__main__":
    manifest = load(DATA / "source-joins-manifest.json")
    print(json.dumps(report(load(DATA / "source-joins.json"), expected=manifest), indent=2))

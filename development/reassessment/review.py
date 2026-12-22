"""Offline two-snapshot reassessment of fictional inventory. No external actions."""

import hashlib
import json
from datetime import date, timedelta
from pathlib import Path

from novatrust.contracts import DAY, record, unique, validate
from novatrust.control_schema import ID, TEXT, choice

ROOT = Path(__file__).parent
FILES = ("inventory.json", "baseline.json", "retest.json")
WINDOW = {"high": 30, "moderate": 90, "low": 180}
LABEL = {"type": "string", "pattern": r"^[A-Za-z0-9_-]{1,64}(?![\s\S])"}
ENTRY = record(asset=ID, rule=ID, result=choice("pass fail error notchecked unknown"))
SCAN = record(id=ID, date=DAY, profile=LABEL, edition=LABEL,
              records={"type": "array", "maxItems": 1000, "items": ENTRY})
ASSET = record(kind=LABEL, owner=ID, system=ID)
RULE = record(severity=choice("high moderate low"), action=TEXT)


def collection(item):
    return {"type": "object", "minProperties": 1, "maxProperties": 100,
            "propertyNames": ID, "additionalProperties": item}


SCOPE = record(profile=LABEL, edition=LABEL, assets=collection(ASSET), rules=collection(RULE))
DECISION = record(binding=LABEL, finding=LABEL, reviewer=ID, reason=TEXT, expires=DAY,
                  approved={"type": "boolean"})


def read_fixture(name, expected):
    if name not in FILES or (ROOT / name).is_symlink():
        raise ValueError("unexpected fixture")
    with (ROOT / name).open("rb") as stream:
        raw = stream.read(100_001)
    if len(raw) > 100_000 or hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("fixture integrity")
    return json.loads(raw, object_pairs_hook=unique)


def normalize(scan, scope):
    validate(SCAN, scan)
    if any(scan[key] != scope[key] for key in ("profile", "edition")):
        raise ValueError("incomparable profile or edition")
    rows = {}
    for item in scan["records"]:
        key = item["asset"], item["rule"]
        if key in rows or key[0] not in scope["assets"] or key[1] not in scope["rules"]:
            raise ValueError("duplicate or unregistered observation")
        rows[key] = {"pass": "PASS", "fail": "FAIL"}.get(item["result"], "UNKNOWN")
    return rows


def metrics(rows, total):
    passed = sum(value == "PASS" for value in rows.values())
    failed = sum(value == "FAIL" for value in rows.values())
    return {"expected": total, "missing": total - len(rows), "passed": passed,
            "failed": failed, "unknown": total - passed - failed,
            "pass_percent": round(100 * passed / total, 2)}


def disposition(decision, owner, today):
    if decision is None:
        return "NONE"
    if not decision["approved"] or decision["reviewer"] != "P006" or owner == "P006":
        return "UNAPPROVED"
    return "EXPIRED" if date.fromisoformat(decision["expires"]) <= today else "ACTIVE"


def compare(module, scope, baseline, retest, today, decisions=()):
    validate(SCOPE, scope)
    if module not in ("M16", "M21") or type(today) is not date:
        raise ValueError("invalid review context")
    if scope["profile"] != {"M16": "aws-exercise", "M21": "linux-exercise"}[module]:
        raise ValueError("unexpected module profile")
    old, new = (normalize(scan, scope) for scan in (baseline, retest))
    start, end = (date.fromisoformat(scan["date"]) for scan in (baseline, retest))
    if (not start < end == today or end - start > timedelta(days=30)
            or baseline["id"] == retest["id"]):
        raise ValueError("stale or replayed assessment")
    expected = [(a, r) for a in sorted(scope["assets"]) for r in sorted(scope["rules"])]
    complete = len(old) == len(new) == len(expected)
    approvals = {}
    for item in decisions:
        validate(DECISION, item)
        if item["finding"] in approvals:
            raise ValueError("duplicate disposition")
        approvals[item["finding"]] = item
    runs = [scan | {"records": sorted(scan["records"], key=lambda r: (r["asset"], r["rule"]))}
            for scan in (baseline, retest)]
    runs_digest = hashlib.sha256(json.dumps(runs, sort_keys=True).encode()).hexdigest()
    findings = []
    for asset, rule in expected:
        before = old.get((asset, rule), "UNKNOWN")
        after = new.get((asset, rule), "UNKNOWN")
        if "FAIL" not in (before, after):
            continue
        first = start if before == "FAIL" else end
        definition = scope["rules"][rule]
        owner = scope["assets"][asset]["owner"]
        key = [module, asset, rule, scope["profile"], scope["edition"]]
        identity = hashlib.sha256(json.dumps(key).encode()).hexdigest()
        closed = complete and after == "PASS"
        context = [identity, scope["assets"][asset], definition, runs_digest]
        binding = hashlib.sha256(json.dumps(context, sort_keys=True).encode()).hexdigest()
        decision = approvals.pop(identity, None)
        if decision and (decision["binding"] != binding or closed):
            raise ValueError("stale disposition")
        findings.append({
            "binding": binding,
            "id": identity, "asset": asset, "rule": rule, "owner": owner,
            "first_seen": first.isoformat(), "severity": definition["severity"],
            "due": (first + timedelta(days=WINDOW[definition["severity"]])).isoformat(),
            "action": definition["action"], "before": before, "after": after,
            "state": "CLOSED" if closed else "OPEN",
            "closure_source": retest["id"] if closed else None,
            "exception": disposition(decision, owner, today),
        })
    if approvals:
        raise ValueError("unmatched disposition")
    return {"module": module, "profile": scope["profile"], "edition": scope["edition"],
            "runs": [baseline["id"], retest["id"]], "as_of": today.isoformat(),
            "complete": complete, "baseline": metrics(old, len(expected)),
            "retest": metrics(new, len(expected)), "findings": findings}


def fixtures():
    hashes = json.loads((ROOT / "sha256.json").read_text(), object_pairs_hook=unique)
    if set(hashes) != set(FILES):
        raise ValueError("unexpected manifest")
    scope, first, last = (read_fixture(name, hashes[name]) for name in FILES)
    for data in (scope, first, last):
        if set(data) != {"M16", "M21"}:
            raise ValueError("missing or unexpected module")
    return hashes, scope, first, last


def report():
    hashes, scope, first, last = fixtures()
    return {"synthetic": True, "sha256": hashes,
            "reviews": [compare(m, scope[m], first[m], last[m], date(2026, 12, 15))
                        for m in sorted(scope)]}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))

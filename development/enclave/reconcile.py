"""Review eight fictional system security plan statements against a local projection."""

import json
from hashlib import sha256
from pathlib import Path

from novatrust.contracts import BOOL, load, record, validate
from novatrust.control_schema import choice, optional

SAMPLE = Path(__file__).with_name("export.json")
FLAG = optional(BOOL)
NUMBER = optional({"type": "integer", "minimum": 0, "maximum": 36500})
RESOURCES = {
    "CA01": ("ConditionalAccess", "staff", record(requireCompliantDevice=FLAG,
                                               blockLegacyClients=FLAG)),
    "MD01": ("Intune", "managed", record(lockMinutes=NUMBER, requireUnlock=FLAG)),
    "AU01": ("Audit", "tenant", record(retentionDays=NUMBER, recordActor=FLAG,
                                      alertOnFailure=FLAG, restrictDeletion=FLAG)),
}
RULES = (
    ("A1", "CA01", "requireCompliantDevice", "3.1.1", "eq", True),
    ("A2", "CA01", "blockLegacyClients", "3.1.2", "eq", True),
    ("A3", "MD01", "lockMinutes", "3.1.10", "max", 15),
    ("A4", "MD01", "requireUnlock", "3.1.10", "eq", True),
    ("L1", "AU01", "retentionDays", "3.3.1", "min", 180),
    ("L2", "AU01", "recordActor", "3.3.2", "eq", True),
    ("L3", "AU01", "alertOnFailure", "3.3.4", "eq", True),
    ("L4", "AU01", "restrictDeletion", "3.3.8", "eq", True),
)


def resource_schema(key):
    kind, _, settings = RESOURCES[key]
    return record(id={"const": key}, type={"const": kind},
                  scope=choice("staff managed tenant subset"),
                  mode=choice("enabled disabled reportOnly"), settings=settings)


EXPORT = record(
    synthetic={"const": True}, tenant={"const": "EXAMPLE"}, date={"const": "2026-12-15"},
    resources={"type": "array", "maxItems": len(RESOURCES),
               "items": {"oneOf": [resource_schema(k) for k in RESOURCES]}},
)


def evaluate(resource, field, operator, expected):
    if resource is None:
        return "UNKNOWN", "absent resource"
    if resource["scope"] != RESOURCES[resource["id"]][1]:
        return "FAIL", "assignment differs"
    if resource["mode"] != "enabled":
        return "FAIL", "not enforced"
    if field == "requireUnlock":
        interval = resource["settings"]["lockMinutes"]
        if interval == 0:
            return "FAIL", "automatic lock disabled"
        if interval is None and resource["settings"][field] is True:
            return "UNKNOWN", "lock status missing"
    value = resource["settings"][field]
    if value is None:
        return "UNKNOWN", "missing observation"
    if operator == "max":
        meets = 0 < value <= expected
    elif operator == "min":
        meets = value >= expected
    else:
        meets = value == expected
    return ("PASS", "matches") if meets else ("FAIL", "setting differs")


def review(export):
    validate(EXPORT, export)
    records = {r["id"]: r for r in export["resources"]}
    if len(records) != len(export["resources"]):
        raise ValueError("duplicate policy identity")
    rows = []
    for key, name, field, candidate, operator, expected in RULES:
        resource = records.get(name)
        status, reason = evaluate(resource, field, operator, expected)
        policy = dict(expected_scope=RESOURCES[name][1], expected_mode="enabled",
                      scope=resource["scope"] if resource else None,
                      mode=resource["mode"] if resource else None)
        rows.append(dict(policy=policy, requirement=key, candidate=candidate, resource=name, field=field,
                         operator=operator, expected=expected, status=status, reason=reason,
                         observed=resource["settings"][field] if resource else None))
        if field == "requireUnlock":
            rows[-1]["lockMinutes"] = resource["settings"]["lockMinutes"] if resource else None
    payload = json.dumps(export, sort_keys=True, separators=(",", ":")).encode()
    return {"synthetic": True, "date": export["date"], "tenant": export["tenant"],
            "projection_sha256": sha256(payload).hexdigest(), "rows": rows}


if __name__ == "__main__":
    print(json.dumps(review(load(SAMPLE)), indent=2))

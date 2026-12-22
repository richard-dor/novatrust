"""Quarterly review exercise using normalized fictional human accounts."""

import json

from .contracts import BOOL, DATA, index, load, record, validate
from .core import AS_OF, verify

SYSTEMS = ("aws", "github", "idp")
ACCOUNT = record(
    person={"type": ["string", "null"], "pattern": "^P[0-9]{3}$", "maxLength": 4},
    enabled=BOOL,
    admin=BOOL,
    approved={"type": ["boolean", "null"]},
)
EXPORT = record(
    as_of={"const": AS_OF.isoformat()},
    count={"type": "integer", "minimum": 1, "maximum": 99},
    accounts=index("A[0-9]{2}", ACCOUNT),
)
EXPORT["properties"]["accounts"]["propertyNames"]["maxLength"] = 3
EXPORTS = record(**{name: EXPORT for name in SYSTEMS})


def exceptions(account, people):
    person = people.get(account["person"])
    if person is None:
        yield "UNMATCHED_OWNER"
    elif account["enabled"] and not person["active"]:
        yield "ENABLED_LEAVER"
    if account["enabled"] and account["admin"]:
        if account["approved"] is None:
            yield "APPROVAL_UNKNOWN"
        elif not account["approved"]:
            yield "UNAPPROVED_ADMIN"


def packets(exports):
    validate(EXPORTS, exports)
    scenario = load(DATA / "orion.json")
    verify(scenario, load(DATA / "catalog.json"))
    people = scenario["people"]
    result = []
    for name in SYSTEMS:
        source = exports[name]
        accounts = source["accounts"]
        if len(accounts) != source["count"]:
            raise ValueError("account population mismatch")
        rows = [
            {"account": key, **account, "exceptions": list(exceptions(account, people))}
            for key, account in sorted(accounts.items())
        ]
        result.append({
            "system": name,
            "as_of": source["as_of"],
            "synthetic": True,
            "declared": source["count"],
            "examined": len(rows),
            "flagged_accounts": sum(bool(row["exceptions"]) for row in rows),
            "rows": rows,
            "signoff": {"reviewer": None, "decision": None, "date": None},
        })
    return result


def recheck(original, corrected):
    """Compare two projections of the same cutoff without granting sign-off."""
    def indexed(exports):
        return {(p["system"], r["account"]): r for p in packets(exports) for r in p["rows"]}

    before, after = indexed(original), indexed(corrected)
    changes = []
    for key in sorted(before.keys() | after.keys()):
        old, new = before.get(key, {}), after.get(key, {})
        previous = set(old.get("exceptions", []))
        current = set(new.get("exceptions", []))
        for issue in sorted(previous | current):
            if not new:
                state = "MISSING"
            elif old and old["person"] != new["person"]:
                state = "IDENTITY_CHANGED"
            elif issue not in previous:
                state = "NEW"
            elif issue in current:
                state = "OPEN"
            elif current:
                state = "REVIEW"
            else:
                state = "CLEARED_IN_SNAPSHOT"
            changes.append(dict(system=key[0], account=key[1], exception=issue, state=state,
                                prior_person=old.get("person"), current_person=new.get("person"),
                                prior_flag=issue in previous, current_flag=issue in current))
    return changes


if __name__ == "__main__":
    print(json.dumps(packets(load(DATA / "quarterly-access.json")), indent=2))

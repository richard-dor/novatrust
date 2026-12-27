"""Offline review queue for the fixed synthetic reference assessment."""

import json
from copy import deepcopy
from datetime import date
from hashlib import sha256

from .contracts import DATA, DAY, load, record, validate
from .control_schema import ID, TEXT, many
from .core import AS_OF, evaluate

AUTHORITY = "P001"
DECISION = record(
    control=ID, owner=ID, authority=ID, reason=TEXT, issued=DAY, expires=DAY,
    evidence_digest={"type": "string", "pattern": "^[0-9a-f]{64}$", "maxLength": 64},
)


def binding(data, report, result):
    """Include the specific evidence and evaluated dependencies, not unrelated results."""
    control = report["controls"][result["control"]]
    payload = {
        "enterprise": data["enterprise"], "version": report["version"],
        "system": data["systems"][control["asset"]],
        "authority": {"id": AUTHORITY, "record": data["people"].get(AUTHORITY)},
        "control": control, "result": result,
        "observation": data["evidence"].get(result["evidence"]),
        "person": data["people"].get(result["person"]),
        "account": data["access"].get(result["subject"]),
    }
    return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def queue(data, today, decisions=None):
    """Apply separately supplied fictional decisions to a historical report."""
    if type(today) is not date or today < AS_OF:
        raise ValueError("invalid review date")
    if decisions is None:
        decisions = []
    validate(many(DECISION, 0), decisions)
    report = evaluate(data)
    pending = {}
    for decision in decisions:
        control = decision["control"]
        if control in pending:
            raise ValueError("duplicate decision")
        pending[control] = decision
    rows = []
    for result in report["results"]:
        if result["status"] == "PASS":
            continue
        key = result["control"]
        digest = binding(data, report, result)
        state = "OPEN" if result["status"] == "FAIL" else "NEEDS_EVIDENCE"
        decision = pending.pop(key, None)
        if decision:
            authority = decision["authority"]
            person = data["people"].get(authority, {})
            if (authority != AUTHORITY or not person.get("active")
                    or person.get("role") != "CEO and risk authority"
                    or authority in (result["owner"], result["person"])
                    or decision["owner"] != result["owner"]):
                raise ValueError("invalid authority or owner")
            issued = date.fromisoformat(decision["issued"])
            expires = date.fromisoformat(decision["expires"])
            if issued < AS_OF or issued > today or expires <= issued:
                raise ValueError("invalid decision interval")
            if state != "OPEN" or decision["evidence_digest"] != digest:
                raise ValueError("decision does not match failure")
            state = "REOPENED" if today >= expires else "TEMPORARY_EXCEPTION"
        rows.append({"control": key, "owner": result["owner"], "subject": result["subject"],
                     "evidence": result["evidence"], "evidence_digest": digest,
                     "observed_status": result["status"], "state": state,
                     "decision": deepcopy(decision)})
    if pending:
        raise ValueError("unmatched decision")
    return {"synthetic": True, "assessment": AS_OF.isoformat(), "review": today.isoformat(),
            "storage_change": report["storage_change"], "items": rows}


def demonstration():
    original = load(DATA / "orion.json")
    retest = deepcopy(original)
    retest["evidence"]["E11"]["value"] = False
    decisions = load(DATA / "review-exercise.json")
    return {
        "baseline": queue(original, AS_OF),
        "retest": queue(retest, AS_OF, decisions),
        "expiry": queue(retest, date(2026, 12, 16), decisions),
    }


if __name__ == "__main__":
    print(json.dumps(demonstration(), indent=2))

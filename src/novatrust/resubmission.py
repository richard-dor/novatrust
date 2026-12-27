"""Replay one fictional sample replacement against a fixed collection snapshot."""

import json
from copy import deepcopy
from hashlib import sha256

from .contracts import DATA, load, record, validate
from .control_schema import ID, TEXT
from .requests import register

DECISION = record(reviewer=ID, reason=TEXT, binding={"type": "string", "pattern": "^[0-9a-f]{64}$",
                                                   "maxLength": 64})


def resubmit(data, request, replacement, decision=None):
    """Recheck the source and require separate QA for every changed submission."""
    original = {row["id"]: row for row in register(data)}
    if request not in original or original[request]["type"] != "sample":
        raise ValueError("expected a sample request")
    before = original[request]
    key = before["evidence"]
    prior = data["evidence"].get(key)
    if not isinstance(replacement, dict) or replacement.get("reviewed") is not False:
        raise ValueError("a replacement cannot supply its own review")
    if prior is not None and replacement == (prior | {"reviewed": False}):
        raise ValueError("unchanged submission")
    updated = deepcopy(data)
    updated["evidence"][key] = deepcopy(replacement)
    pending = next(row for row in register(updated) if row["id"] == request)
    account = data["access"].get(replacement.get("account"))
    context = [before, prior, pending, replacement, account, data["systems"][replacement["asset"]]]
    binding = sha256(json.dumps(context, sort_keys=True).encode()).hexdigest()
    after = pending
    if decision is not None:
        validate(DECISION, decision)
        reviewer = decision["reviewer"]
        person = data["people"].get(reviewer, {})
        if (reviewer != "P006" or reviewer == before["owner"] or not person.get("active")
                or person.get("role") != "Assurance Lead"):
            raise ValueError("ineligible reviewer")
        if decision["binding"] != binding or pending["review"] != "pending":
            raise ValueError("stale decision or ineligible submission")
        updated["evidence"][key]["reviewed"] = True
        after = next(row for row in register(updated) if row["id"] == request)
    return {"synthetic": True, "binding": binding, "before": before, "submitted": pending,
            "after": deepcopy(after), "decision": deepcopy(decision),
            "original": deepcopy(prior), "replacement": deepcopy(replacement)}


if __name__ == "__main__":
    scenario = load(DATA / "orion.json")
    corrected = scenario["evidence"]["E12"] | {"modifications": 0}
    print(json.dumps(resubmit(scenario, "CTL02-sample", corrected), indent=2))

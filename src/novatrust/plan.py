"""Offline preventive decisions on normalized, synthetic AWS storage proposals."""

import hashlib
import json
from datetime import date

from .contracts import BOOL, DATA, DAY, load, record, validate
from .core import AS_OF, policy

RULES = {"private": "CTL04", "encrypted": "CTL03", "logging": "CTL05"}
FLAG = {"type": ["boolean", "null"]}
PLAN = record(
    asset={"const": "SYS004"},
    resource={"const": "aws_s3_bucket.archive"},
    **dict.fromkeys(RULES, FLAG),
)
DECISION = record(
    owner={"type": "string"},
    approved=BOOL,
    rule={"enum": list(RULES.values())},
    digest={"type": "string"},
    issued=DAY,
    expires=DAY,
)


def fingerprint(plan):
    payload = json.dumps(plan, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode()).hexdigest()


def assess(plan, today, decision=None):
    """Only the caller supplies a trusted clock and a separate decision record."""
    validate(PLAN, plan)
    if type(today) is not date:
        raise ValueError("invalid assessment date")
    digest = fingerprint(plan)
    grants = {}
    if decision is not None:
        validate(DECISION, decision)
        issued = date.fromisoformat(decision["issued"])
        expires = date.fromisoformat(decision["expires"])
        if expires <= issued:
            raise ValueError("invalid decision interval")
        data = load(DATA / "orion.json")
        owner = data["systems"][plan["asset"]]["owner"]
        if (decision["rule"] == "CTL04" and decision["approved"] and issued <= today
                and decision["digest"] == digest
                and decision["owner"] == owner and data["people"][owner]["active"]):
            grants[decision["rule"]] = (owner, expires)
    outcomes = {
        rule: policy(plan[field], today, *grants.get(rule, ()))
        for field, rule in RULES.items()
    }
    verdict = next(v for v in ("BLOCK", "EXCEPTION", "ALLOW") if v in outcomes.values())
    return {"synthetic": True, "digest": digest, "as_of": today.isoformat(),
            "rules": outcomes, "decision": verdict}


if __name__ == "__main__":
    proposal = load(DATA / "storage-plan.json")
    approval = load(DATA / "storage-decision.json")
    print(json.dumps([
        assess(proposal, AS_OF),
        assess(proposal, AS_OF, approval),
        assess(proposal, date.fromisoformat(approval["expires"]), approval),
    ], indent=2))

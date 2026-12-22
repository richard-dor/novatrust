"""Reconcile a bounded synthetic main history with revision-bound decisions."""

import json
from datetime import datetime, timedelta
from pathlib import Path

from novatrust.contracts import BOOL, load, record, validate
from novatrust.control_schema import ID, many, optional

ROOT = Path(__file__).parent
TIME = {"type": "string", "format": "date-time",
        "pattern": r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?Z\Z"}
DECISION = record(by=ID, revision=ID, at=TIME, approved=BOOL)
PULL = record(author=ID, head=ID, merged=ID, emergency=BOOL,
              authorization=optional(DECISION), review=optional(DECISION))
UPDATE = record(before=ID, after=ID, at=TIME, actor=ID, pr=optional(ID))


def keyed(schema):
    return {"type": "object", "propertyNames": ID, "maxProperties": 128,
            "additionalProperties": schema}


POPULATION = record(
    repository={"const": "fictional/orders"}, branch={"const": "main"},
    start=TIME, end=TIME, observed=TIME, base=ID, tip=ID,
    count={"type": "integer", "minimum": 1, "maximum": 128},
    identities=keyed(ID), reviewers=many(ID), authorizers=many(ID), updates=many(UPDATE),
)
instant = datetime.fromisoformat


def reconcile(population, evidence):
    validate(POPULATION, population)
    validate(keyed(PULL), evidence)
    start, end, observed = (instant(population[k]) for k in ("start", "end", "observed"))
    updates = population["updates"]
    if len(updates) != population["count"] or not start < end <= observed:
        raise ValueError("invalid population window or count")
    previous, last = population["base"], start
    revisions, pulls = {previous}, set()
    for change in updates:
        at = instant(change["at"])
        if (change["before"] != previous or change["after"] in revisions
                or not last <= at < end):
            raise ValueError("inconsistent main history")
        previous, last = change["after"], at
        revisions.add(previous)
        key = change["pr"]
        if key is not None:
            if key in pulls or (key in evidence and evidence[key]["merged"] != previous):
                raise ValueError("inconsistent pull binding")
            pulls.add(key)
    if previous != population["tip"] or set(evidence) - pulls:
        raise ValueError("unreconciled population")


def assess(change, pull, population):
    if change["pr"] is None:
        return "FAIL", ["DIRECT_PUSH"]
    if pull is None:
        return "UNKNOWN", ["MISSING_PULL"]
    identities = population["identities"]
    involved = {identities.get(change["actor"]), identities.get(pull["author"])}
    failures, gaps = [], []
    if None in involved:
        gaps.append("UNKNOWN_ACTOR")
    merged = instant(change["at"])
    observed = instant(population["observed"])
    emergency = pull["emergency"]
    if not emergency and pull["authorization"] is not None:
        raise ValueError("unexpected emergency decision")
    for field in (["authorization", "review"] if emergency else ["review"]):
        decision = pull[field]
        retrospective = emergency and field == "review"
        deadline = merged + timedelta(hours=24)
        if decision is None:
            if retrospective and observed >= deadline:
                failures.append("OVERDUE_REVIEW")
            else:
                gaps.append("MISSING_" + field.upper())
            continue
        person = identities.get(decision["by"])
        allowed = population["reviewers" if field == "review" else "authorizers"]
        if person is None:
            gaps.append("UNKNOWN_" + field.upper())
        elif person in involved or person not in allowed:
            failures.append("INELIGIBLE_" + field.upper())
        if field == "authorization" and person is not None:
            involved.add(person)
        if not decision["approved"] or decision["revision"] != pull["head"]:
            failures.append("INVALID_" + field.upper())
        at = instant(decision["at"])
        timely = merged < at <= deadline if retrospective else at < merged
        if not timely or at > observed:
            failures.append("TIMING_" + field.upper())
    return ("FAIL" if failures else "UNKNOWN" if gaps else "PASS"), failures + gaps


def audit(population, evidence):
    reconcile(population, evidence)
    rows = []
    for change in population["updates"]:
        pull = evidence.get(change["pr"])
        status, reasons = assess(change, pull, population)
        rows.append({"revision": change["after"], "pr": change["pr"],
                     "status": status, "reasons": reasons})
    return {"synthetic": True, "repository": population["repository"],
            "branch": population["branch"], "observed": population["observed"],
            "examined": len(rows), "rows": rows}


if __name__ == "__main__":
    print(json.dumps(audit(load(ROOT / "population.json"),
                           load(ROOT / "evidence.json")), indent=2))

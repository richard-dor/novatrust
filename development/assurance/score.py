"""Bounded synthetic Rev 2 assessment. Unverified weights stop scoring."""

import hashlib
import json
from datetime import date, timedelta

EDITION = "800-171r2 / DoD 1.2.1 / 2020-06-24"
SYSTEM = "CEDAR"
COUNTS = (22, 3, 9, 9, 11, 3, 6, 9, 2, 6, 3, 4, 16, 7)
POPULATION = tuple(f"3.{family}.{item}" for family, count in enumerate(COUNTS, 1)
                   for item in range(1, count + 1))
WEIGHTS = {"3.1.12": 5, "3.3.2": 3, "3.5.5": 1, "3.5.3": 5, "3.13.11": 5}
PARTIAL = {"3.5.3": "remote and privileged only", "3.13.11": "encryption without FIPS validation"}
DAY = date(2026, 12, 26)


def fixture():
    return [{"system": SYSTEM, "requirement": key, "status": "implemented",
             "evidence": f"{SYSTEM}-{key}"} for key in POPULATION]


def assess(records, *, edition, ssp):
    def blocked(reason):
        return dict(score=None, blocker=reason, deductions=[])

    if edition != EDITION:
        return blocked("unsupported edition")
    if ssp != "CEDAR-SSP-1":
        return blocked("missing or unmatched SSP")
    seen = {}
    try:
        records = iter(records)
    except TypeError:
        return blocked("malformed evidence population")
    for row in records:
        if not isinstance(row, dict):
            return blocked("malformed evidence record")
        key = row.get("requirement")
        if row.get("system") != SYSTEM or key not in POPULATION:
            return blocked("outside system or population")
        if row.get("evidence") != f"{SYSTEM}-{key}" or row.get("status") in (None, "unknown"):
            return blocked(f"missing or unknown evidence {key}")
        if key in seen and seen[key] != row:
            return blocked(f"conflicting evidence {key}")
        seen[key] = row
    if set(seen) != set(POPULATION):
        return blocked("incomplete population")
    deductions = []
    for key in POPULATION:
        row = seen[key]
        status = row["status"]
        if status == "implemented":
            continue
        if status in ("temporary deficiency", "enduring exception"):
            return blocked(f"{key} requires documented {status} review")
        if status in ("missing", "planned") and key in WEIGHTS:
            points = WEIGHTS[key]
        elif key in PARTIAL and status == PARTIAL[key]:
            points = 3
        else:
            return blocked(f"unsupported disposition or weight {key}")
        # M16 identity convention. A separate assessment profile prevents AWS collisions.
        rule = "REQ_" + key.replace(".", "_")
        identity = ["M16", SYSTEM, rule, "cedar-rev2", "v1"]
        deductions.append(dict(requirement=key, points=points, evidence=row["evidence"],
                               owner="CEDAR-LEAD", due=(DAY + timedelta(days=30)).isoformat(),
                               action_id=hashlib.sha256(json.dumps(identity).encode()).hexdigest(),
                               action=f"Correct {key} and independently retest."))
    return dict(score=110 - sum(d["points"] for d in deductions), deductions=deductions,
                system=SYSTEM, edition=edition, ssp=ssp, population=len(seen), synthetic=True)


if __name__ == "__main__":
    sample = fixture()
    for item in sample:
        if item["requirement"] in ("3.1.12", "3.3.2", "3.5.5"):
            item["status"] = "missing"
    print(json.dumps(assess(sample, edition=EDITION, ssp="CEDAR-SSP-1"), indent=2))

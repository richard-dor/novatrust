"""Draft collection groups for fictional audits. No evidence is sent."""

import json
from copy import deepcopy
from hashlib import sha256
from pathlib import Path

from novatrust.contracts import DATA, load, record, validate
from novatrust.control_schema import ID, TEXT, choice, many

ROOT = Path(__file__).parent
REQUEST = record(
    id=ID, audit=choice("SOC2 ISO HIPAA"), owner=ID, scope=ID,
    period={"type": "string", "pattern": "^[0-9]{4}-(0[1-9]|1[0-2])$", "maxLength": 7},
    hours={"type": "integer", "minimum": 1}, control=ID, artifact=ID,
    audience=choice("INTERNAL RESTRICTED"),
)
REVIEW = record(ids=many(ID, 2), digest={"type": "string"}, reviewer=ID,
                reason=TEXT, split=many(ID, 0))


def fingerprint(rows):
    return _digest(rows, load(DATA / "catalog.json")["controls"], load(DATA / "orion.json")["systems"])


def _digest(rows, controls, systems):
    ordered = sorted(rows, key=lambda row: row["id"])
    context = [(row, controls[row["control"]], systems[row["scope"]]) for row in ordered]
    return sha256(json.dumps(context, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def consolidate(requests, reviews):
    validate(many(REQUEST), requests)
    validate(many(REVIEW, 0), reviews)
    by_id = {row["id"]: row for row in requests}
    if len(by_id) != len(requests):
        raise ValueError("duplicate request ID")
    controls = load(DATA / "catalog.json")["controls"]
    enterprise = load(DATA / "orion.json")
    systems = enterprise["systems"]
    reviewer = enterprise["people"].get("P006", {})
    if reviews and (reviewer.get("active") is not True or reviewer.get("role") != "Assurance Lead"):
        raise ValueError("review authority unavailable")
    for row in requests:
        if (controls.get(row["control"], {}).get("asset") != row["scope"]
                or systems.get(row["scope"], {}).get("owner") != row["owner"]):
            raise ValueError("invalid scope or owner")
    grouped = {}
    reviewed = set()
    for review in reviews:
        ids = set(review["ids"])
        if not ids <= by_id.keys() or reviewed & ids or not set(review["split"]) <= ids:
            raise ValueError("invalid review membership")
        reviewed.update(ids)
        rows = [by_id[key] for key in sorted(ids)]
        if review["reviewer"] != "P006" or _digest(rows, controls, systems) != review["digest"]:
            raise ValueError("unauthorized or stale review")
        for row in rows:
            if row["owner"] == review["reviewer"]:
                raise ValueError("self review")
            if row["id"] not in review["split"] and row["audience"] == "INTERNAL":
                grouped[row["id"]] = review["digest"]
    asks = {}
    for key, row in sorted(by_id.items()):
        fields = {k: v for k, v in row.items() if k not in ("id", "audit")}
        group = (grouped.get(key, key), tuple(sorted(fields.items())))
        ask = asks.setdefault(group, {**fields, "origins": []})
        ask["origins"].append({"id": key, "audit": row["audit"]})
    return {"synthetic": True, "before": len(requests), "after": len(asks),
            "actual_human_reviews": 0, "review_trail": deepcopy(reviews), "asks": list(asks.values())}


if __name__ == "__main__":
    print(json.dumps(consolidate(load(ROOT / "requests.json"), load(ROOT / "reviews.json")),
                     indent=2))

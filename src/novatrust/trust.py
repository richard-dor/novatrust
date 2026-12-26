"""Explain synthetic evidence quality without changing the reference report."""

import json
from hashlib import sha256

from .contracts import DATA, load
from .core import evaluate, quality_gaps


def provenance(key, item):
    if item is None:
        return {"presence": "ABSENT", "record_sha256": None}
    payload = json.dumps([key, item], sort_keys=True, separators=(",", ":")).encode()
    return {"presence": "NO_VALUE" if item["value"] is None else "OBSERVED",
            "record_sha256": sha256(payload).hexdigest()}


def queue(data):
    """Return a review queue from verified scenario bindings."""
    rows = evaluate(data)["ranking"]
    return [
        {
            "id": row["id"],
            **provenance(row["id"], data["evidence"].get(row["id"])),
            "control": row.get("control"),
            "source": row.get("source"),
            "date": row.get("date"),
            "score": row["score"],
            "gaps": quality_gaps(row),
        }
        for row in rows
    ]


def demonstration():
    data = load(DATA / "orion.json")
    # A new fictional retention observation, explicitly negative and unreviewed.
    data["evidence"]["E20"] = {
        "control": "CTL10", "asset": "SYS003", "source": "cloud-config.SYS003",
        "value": False, "date": "2026-12-15", "reviewed": False,
        "reliability": "attested", "modifications": None,
    }
    return data


if __name__ == "__main__":
    print(json.dumps({"scenario": "synthetic supplement", "ranking": queue(demonstration())},
                     indent=2))

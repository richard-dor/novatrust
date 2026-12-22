"""M09 offline exercise. Never query or change provider resources."""

import hashlib
import json
from datetime import datetime, timedelta, timezone

from .contracts import BOOL, DATA, load, record, validate
from .control_schema import choice, optional
from .prowler import normalize

DAYS = {"type": "integer", "minimum": 0, "maximum": 36500}
FACTS = record(
    timestamp={"type": "integer"},
    asset={"type": "string"},
    encryption=optional(choice("aws:kms AES256 none")),
    tls_required=optional(BOOL),
    access_logging=optional(BOOL),
    versioning=optional(choice("Enabled Suspended")),
    log_retention_days=optional(DAYS),
    replication=optional(choice("Enabled Disabled")),
    last_restore_age_days=optional(DAYS),
    policy_review_age_days=optional(DAYS),
    delete_protection=optional(BOOL),
)
# Candidate criteria for this exercise, with locally proposed thresholds.
RULES = {
    "encryption": ("CC6.1", lambda x: x in ("aws:kms", "AES256")),
    "tls_required": ("CC6.7", bool),
    "access_logging": ("CC7.2", bool),
    "versioning": ("CC7.5", lambda x: x == "Enabled"),
    "log_retention_days": ("CC7.2", lambda x: x >= 90),
    "replication": ("CC7.5", lambda x: x == "Enabled"),
    "last_restore_age_days": ("CC7.5", lambda x: x <= 90),
    "policy_review_age_days": ("CC6.1", lambda x: x <= 30),
    "delete_protection": ("CC6.1", bool),
}


HASH = {"type": "string", "pattern": "^[0-9a-f]{64}$", "maxLength": 64}
ROW = record(rule={"enum": ["CTL04", *RULES]}, candidate={"type": "string"},
             result=choice("PASS FAIL UNKNOWN"))
REPORT = record(
    synthetic={"const": True}, observed={"type": "string", "format": "date-time"},
    asset={"const": "arn:aws:s3:::orion-example"}, facts_sha256=HASH, scanner_sha256=HASH,
    checks={"type": "array", "minItems": 10, "maxItems": 10, "items": ROW},
)


def digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode()).hexdigest()


def assess(facts, scanner):
    validate(FACTS, facts)
    finding = normalize(scanner)
    if facts["asset"] != finding["subject"] or facts["timestamp"] != finding["timestamp"]:
        raise ValueError("unmatched scanner observation")
    criteria = load(DATA / "catalog.json")["controls"]["CTL04"]["soc2"]
    checks = [{"rule": "CTL04", "candidate": criteria, "result": finding["status"]}]
    for name, (candidate, evaluate) in RULES.items():
        value = facts[name]
        status = "UNKNOWN" if value is None else ("PASS" if evaluate(value) else "FAIL")
        checks.append({"rule": name, "candidate": candidate, "result": status})
    observed = datetime.fromtimestamp(finding["timestamp"], timezone.utc)
    body = {"synthetic": True, "observed": observed.isoformat(), "asset": facts["asset"],
            "facts_sha256": digest(facts), "scanner_sha256": digest(scanner),
            "checks": checks}
    return {"report": body, "sha256": digest(body)}


def history(end, reports, *, sources=None):
    """Reconcile the expected UTC days for a single asset against report digests."""
    days = {(end - timedelta(days=i)).isoformat(): None for i in reversed(range(14))}
    expected = {name: pair[0] for name, pair in RULES.items()}
    expected["CTL04"] = load(DATA / "catalog.json")["controls"]["CTL04"]["soc2"]
    if sources is None:
        sources = [(load(DATA / "monitoring.json"), load(DATA / "prowler-synthetic.json"))]
    replay = {}
    for facts, scanner in sources:
        snapshot = assess(facts, scanner)
        day = datetime.fromisoformat(snapshot["report"]["observed"]).date().isoformat()
        if day in replay:
            raise ValueError("ambiguous source day")
        replay[day] = snapshot
    for item in reports:
        validate(record(report=REPORT, sha256=HASH), item)
        body = item["report"]
        if digest(body) != item["sha256"]:
            raise ValueError("untrusted report")
        if {row["rule"]: row["candidate"] for row in body["checks"]} != expected:
            raise ValueError("unexpected coverage")
        instant = datetime.fromisoformat(body["observed"])
        if instant.utcoffset() != timedelta(0):
            raise ValueError("expected UTC")
        day = instant.date().isoformat()
        if day not in days or days[day] is not None:
            raise ValueError("duplicate or out-of-window day")
        if replay.get(day) != item:
            raise ValueError("report does not match source replay")
        days[day] = item["sha256"]
    return days


def exercise():
    facts = load(DATA / "monitoring.json")
    scanner = load(DATA / "prowler-synthetic.json")
    snapshot = assess(facts, scanner)
    end = datetime.fromisoformat(snapshot["report"]["observed"]).date()
    trial = []
    for enabled in (True, False, True):
        result = assess(facts | {"tls_required": enabled}, scanner)
        trial.append(next(row["result"] for row in result["report"]["checks"]
                          if row["rule"] == "tls_required"))
    return {"snapshot": snapshot, "synthetic_days": history(end, [snapshot]),
            "hypothetical_tls_sequence": trial, "live_days": 0}


if __name__ == "__main__":
    print(json.dumps(exercise(), indent=2))

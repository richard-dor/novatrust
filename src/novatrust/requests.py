"""Synthetic audit collection snapshot for the ten reference controls."""

import json
from datetime import date

from .contracts import DATA, load
from .core import AS_OF, evaluate

# One observed sample and three distinct outstanding asks per control.
ASKS = {
    "CTL01": ("Departure export", "Termination SLA", "Leaver population", "Disable ticket history"),
    "CTL02": ("Grant approval", "Privilege matrix", "Admin roster", "Emergency grant log"),
    "CTL03": ("Encryption settings", "Key standard", "Encrypted volume inventory", "Rotation events"),
    "CTL04": ("Access policy", "Sharing standard", "Public resource inventory", "ACL changes"),
    "CTL05": ("Trail settings", "Logging scope", "Regional trail list", "Delivery failures"),
    "CTL06": ("Sign-in policy", "Factor requirements", "Enrolled admins", "Bypass events"),
    "CTL07": ("Endpoint settings", "Protocol minimums", "Listener inventory", "Certificate renewals"),
    "CTL08": ("Processor assessment", "Vendor review procedure", "Processor list", "Vendor escalations"),
    "CTL09": ("Recovery drill", "Recovery objectives", "Backup job list", "Restore failures"),
    "CTL10": ("Retention settings", "Retention schedule", "Log group inventory", "Deletion events"),
}
KINDS = ("sample", "design", "population", "activity")
REVIEW_DAY = date(2026, 12, 16)


def review(item):
    if not item or item["value"] is None:
        return "missing", {}
    checks = {
        "current": item["date"] == AS_OF.isoformat(),
        "direct": item["reliability"] == "direct",
        "unchanged": item["modifications"] == 0,
        "reviewed": item["reviewed"],
    }
    if not all(checks[k] for k in ("current", "direct", "unchanged")):
        return "rejected", checks
    return ("ready" if checks["reviewed"] else "pending"), checks


def register(data):
    report = evaluate(data)
    rows = []
    for result in report["results"]:
        control = result["control"]
        for i, (kind, request) in enumerate(zip(KINDS, ASKS[control], strict=True)):
            due = date(2026, 12, 15 + i)
            evidence = result["evidence"] if i == 0 else None
            state, checks = review(data["evidence"].get(evidence))
            rows.append({
                "id": f"{control}-{kind}", "control": control,
                "candidate": report["controls"][control]["soc2"],
                "owner": result["owner"], "type": kind, "request": request,
                "due": due.isoformat(), "evidence": evidence,
                "receipt": result["receipt"] if evidence else "missing",
                "review": state, "checks": checks,
                "late": due < REVIEW_DAY and state != "ready",
                "sample_result": result["status"] if evidence else None,
            })
    return rows


if __name__ == "__main__":
    print(json.dumps({"synthetic": True, "as_of": REVIEW_DAY.isoformat(),
                      "requests": register(load(DATA / "orion.json"))}, indent=2))

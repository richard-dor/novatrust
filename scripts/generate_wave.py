"""Render Wave 1 examples from the installed NovaTrust synthetic fixtures."""

import csv
from pathlib import Path

from novatrust.contracts import DATA, load
from novatrust.core import evaluate

SAMPLES = Path(__file__).resolve().parents[1] / "docs/capabilities/samples"

# Suggested human procedures supplement the engine's sampled Boolean checks.
PROCEDURES = {
    "enabled": (
        "HR departure list and directory export",
        "Match account to HR ID and verify disabled status for leavers",
    ),
    "approved": (
        "Privilege grant and approval ticket",
        "Compare grantee and role to an authorized approval before grant",
    ),
    "encrypted": (
        "Storage encryption settings",
        "Inspect at-rest encryption for the evidence store",
    ),
    "private": (
        "Effective storage access policy",
        "Check that anonymous reads and public grants are blocked",
    ),
    "logging": (
        "Cloud trail configuration",
        "Verify audit event capture is enabled for the environment",
    ),
    "mfa": (
        "Privileged sign-in policy",
        "Check that privileged users cannot sign in with a password alone",
    ),
    "tls": (
        "Processor endpoint configuration",
        "Verify the payment client requires TLS to the processor",
    ),
    "reviewed": (
        "Processor assurance review record",
        "Check the assessment names this provider and records a completed review",
    ),
    "restored": (
        "Restore drill log",
        "Trace a backup to a successful payment application restore test",
    ),
    "retained": (
        "Retention settings and dated log sample",
        "Compare oldest available event against the agreed retention period",
    ),
}

# Scenario judgments only. Likelihood and impact before and after existing controls.
JUDGMENTS = {
    "R1": (
        "P007",
        "A leaver or unapproved administrator could change payment access",
        (5, 4),
        (4, 4),
        "Revoke stale access and recertify privilege before onboarding",
    ),
    "R2": (
        "P003",
        "Public reads could expose evidence through an authorized decryption path",
        (4, 5),
        (4, 5),
        "Block public access immediately and verify effective permissions",
    ),
    "R3": (
        "P004",
        "Short retention could prevent investigation of unauthorized changes",
        (4, 4),
        (3, 4),
        "Agree a retention window with Legal and retrieve the oldest event",
    ),
    "R4": (
        "P002",
        "A compromised processor could return fraudulent payment notifications",
        (3, 5),
        (2, 5),
        "Verify callback authentication and obtain incident notification terms",
    ),
    "R5": (
        "P002",
        "A failed recovery could interrupt customer settlements",
        (3, 4),
        (2, 4),
        "Repeat a timed restore against an approved recovery target",
    ),
}


def table(folder, name, title, headers, rows):
    with (folder / f"{name}.csv").open("w", encoding="utf-8", newline="") as stream:
        csv.writer(stream, lineterminator="\n").writerows([headers, *rows])
    lines = [
        f"# {title} · Synthetic Orion Dynamics",
        "",
        f"[Download CSV]({name}.csv) · [Catalog](../README.md)",
        "",
    ]
    for row in [headers, ["---"] * len(headers), *rows]:
        lines.append("| " + " | ".join(map(str, row)) + " |")
    (folder / f"{name}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def rating(pair):
    likelihood, impact = pair
    return f"{likelihood} x {impact} = {likelihood * impact}"


def generate(folder):
    folder.mkdir(parents=True, exist_ok=True)
    data = load(DATA / "orion.json")
    baseline = evaluate(data)
    data["evidence"]["E11"]["value"] = False
    after = {row["control"]: row for row in evaluate(data)["results"]}
    data = load(DATA / "orion.json")
    data["evidence"]["E13"]["date"] = "2026-12-14"
    stale = evaluate(data)
    workbook, requests, access, risks = [], [], [], []
    controls = baseline["controls"]
    for row in baseline["results"]:
        cid = row["control"]
        control = controls[cid]
        required, procedure = PROCEDURES[row["test"]]
        workbook.append(
            [
                cid,
                control["objective"],
                control["asset"],
                procedure,
                required,
                row["evidence"],
                row["status"],
                after[cid]["status"],
            ]
        )
        if row["module"] == "M03":
            person = data["people"][row["person"]]
            account = data["access"][row["subject"]]
            access.append(
                [
                    row["person"],
                    person["role"],
                    person["active"],
                    row["subject"],
                    account["privileged"],
                    cid,
                    row["evidence"],
                    row["test"],
                    row["observed"],
                    row["status"],
                    after[cid]["observed"],
                    after[cid]["status"],
                ]
            )

    for case, report in [("Baseline", baseline), ("Stale drill", stale)]:
        evidence = {item["id"]: item for item in report["ranking"]}
        for row in report["results"]:
            if case == "Stale drill" and row["receipt"] != "stale":
                continue
            item = evidence[row["evidence"]]
            review = {"missing": "Awaiting upload", "stale": "Refresh required"}.get(
                row["receipt"], "Reviewed" if item["reviewed"] else "Pending review"
            )
            requests.append(
                [
                    case,
                    item["id"],
                    row["control"],
                    controls[row["control"]]["soc2"],
                    row["owner"],
                    row["subject"],
                    row["source"],
                    PROCEDURES[row["test"]][0],
                    item["date"] if item["value"] is not None else "Unavailable",
                    row["receipt"],
                    review,
                    row["status"],
                ]
            )

    for rid, risk in baseline["risks"].items():
        owner, event, before, residual, treatment = JUDGMENTS[rid]
        if not data["people"][owner]["active"]:
            raise ValueError("Inactive risk owner")
        related = [
            r for r in baseline["results"] if controls[r["control"]]["risk"] == rid
        ]
        assets = sorted({controls[r["control"]]["asset"] for r in related})
        findings = [f"{r['control']} {r['status']} ({r['evidence']})" for r in related]
        risks.append(
            [
                rid,
                risk["title"],
                event,
                ", ".join(assets),
                risk["obligation"],
                owner,
                rating(before),
                ", ".join(findings),
                rating(residual),
                treatment,
            ]
        )

    table(
        folder,
        "workbook",
        "M01 · ITGC testing workbook",
        [
            "Control",
            "Objective",
            "Asset",
            "Manual procedure",
            "Request",
            "Evidence",
            "Baseline",
            "After A01 fix",
        ],
        workbook,
    )
    table(
        folder,
        "access",
        "M03 · Access review and retest",
        [
            "Person",
            "Role",
            "Active",
            "Account",
            "Privileged",
            "Control",
            "Evidence",
            "Test",
            "Before",
            "Finding",
            "After",
            "Retest",
        ],
        access,
    )
    table(
        folder,
        "requests",
        "M04 · Evidence requests and SOC 2 register",
        [
            "Case",
            "Evidence",
            "Control",
            "Candidate CC",
            "Owner",
            "Subject",
            "Source",
            "Request",
            "Observed on",
            "Receipt",
            "Review",
            "Result",
        ],
        requests,
    )
    table(
        folder,
        "risks",
        "M05 · Risk register with illustrative ratings",
        [
            "Risk",
            "Exposure",
            "Scenario and consequence",
            "Assets",
            "Clause",
            "Owner",
            "Inherent",
            "Baseline findings",
            "Residual",
            "Proposed mitigation",
        ],
        risks,
    )


if __name__ == "__main__":
    generate(SAMPLES)

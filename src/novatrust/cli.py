"""Synthetic run and optional in-memory remediation."""

import argparse
import json
from collections import Counter
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from jsonschema import ValidationError

from .contracts import DATA, load
from .core import evaluate
from .prowler import normalize


def digest(value):
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"))
    return sha256(payload.encode("utf-8")).hexdigest()


def assessment(data, scanner, remediate):
    baseline = evaluate(data)
    evaluated = data
    change = None
    if remediate:
        if baseline["results"][0]["status"] != "FAIL":
            raise ValueError("expected a failed departed account check")
        evaluated = deepcopy(data)
        evaluated["evidence"]["E11"]["value"] = False
        change = {"evidence": "E11", "from": True, "to": False}

    report = evaluate(evaluated) if remediate else baseline
    report["scanner"] = normalize(scanner)
    report["lineage"] = {
        "version": 1,
        "test_set": "synthetic-v2",
        "input_sha256": digest(data),
        "evaluated_sha256": digest(evaluated),
        "scanner_sha256": digest(scanner),
        "controls_sha256": digest(report["controls"]),
        "original": baseline["results"],
        "slots": {row["evidence"]: data["evidence"].get(row["evidence"])
                  for row in baseline["results"]},
        "change": change,
    }
    return report


def markdown(report):
    lines = [
        f"# {report['enterprise']} | Synthetic assurance v{report['version']}",
        "",
        "## Control catalog and evidence requests",
        "",
        "Control | Objective | Risk | Clause | SOC 2 | PCI | ISO 27001 | NIST 800-53 | Owner | Subject | Source | Evidence | Receipt | Result",
        "---|---|---|---|---|---|---|---|---|---|---|---|---|---",
    ]
    for row in report["results"]:
        c = report["controls"][row["control"]]
        risk = report["risks"][c["risk"]]
        lines.append(
            " | ".join(
                [
                    row["control"],
                    c["objective"],
                    c["risk"],
                    risk["obligation"],
                    c["soc2"],
                    c["pci"],
                    c["iso27001"],
                    c["nist80053"],
                    row["owner"],
                    row["subject"],
                    row["source"],
                    row["evidence"],
                    row["receipt"],
                    row["status"],
                ]
            )
        )
    p = report["scanner"]
    lines.extend(
        [
            "",
            f"Evaluated {report['results'][0]['timestamp']}. Storage change decision {report['storage_change']}.",
            "",
            f"Independent {p['source']} sample {p['evidence']} for {p['subject']} returned {p['status']} ({p['control']}).",
            "",
            "## Evidence review priority (highest quality first)",
            "",
        ]
    )
    lines.extend(
        f"- {item['id']} scored {item['score']}/4" for item in report["ranking"]
    )
    trace = report["lineage"]
    lines.extend(["", "## Evidence lineage", "",
                  f"Tests {trace['test_set']} · Input SHA-256 {trace['input_sha256']}", "",
                  "Evidence | Source date | Original | Evaluated",
                  "---|---|---|---"])
    for before, after in zip(trace["original"], report["results"], strict=True):
        key = before["evidence"]
        slot = trace["slots"][key]
        observed = slot["date"] if slot else "absent"
        lines.append(f"{key} | {observed} | {before['status']} | {after['status']}")
    if trace["change"]:
        lines.extend(["", "Simulated retest only. E11 was changed in memory."])
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", type=Path, default=DATA / "orion.json")
    parser.add_argument("--prowler", type=Path, default=DATA / "prowler-synthetic.json")
    parser.add_argument("--output", type=Path, default=Path("outputs"))
    parser.add_argument(
        "--remediate", action="store_true", help="disable the sampled departed account"
    )
    args = parser.parse_args()
    try:
        data = load(args.scenario)
        report = assessment(data, load(args.prowler), args.remediate)
        args.output.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix=".pending-", dir=args.output) as staging:
            pending = Path(staging) / "reports"
            pending.mkdir(mode=0o700)
            (pending / "results.json").write_text(
                json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
            )
            (pending / "results.md").write_text(markdown(report), encoding="utf-8")
            run = args.output / Path(staging).name.replace(".pending-", "run-")
            pending.rename(run)
    except (OSError, ValueError, ValidationError) as exc:
        parser.error(f"invalid input or output error ({type(exc).__name__})")
    print(f"Reports: {run}")
    counts = Counter(row["status"] for row in report["results"])
    print(
        " ".join(f"{key}={counts[key]}" for key in ("PASS", "FAIL", "UNKNOWN")),
        "CTL01=" + report["results"][0]["status"],
        "storage=" + report["storage_change"],
    )


if __name__ == "__main__":
    main()

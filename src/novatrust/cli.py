"""Synthetic run and optional in-memory remediation."""

import argparse
import json
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from jsonschema import ValidationError

from .contracts import DATA, load
from .core import evaluate
from .prowler import normalize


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
        report = evaluate(data)
        if args.remediate:
            if report["results"][0]["status"] != "FAIL":
                parser.error("expected a failed departed account check")
            data["evidence"]["E11"]["value"] = False
            report = evaluate(data)
        report["scanner"] = normalize(load(args.prowler))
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

"""Consumer-facing samples must agree with the installed application."""

import csv
import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote

from novatrust.contracts import DATA, load
from scripts.generate_wave import SAMPLES, generate

ROOT = SAMPLES.parents[2]


def rows(name):
    with (SAMPLES / f"{name}.csv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def run_cli(*options):
    with TemporaryDirectory() as output:
        subprocess.run(
            [sys.executable, "-m", "novatrust.cli", "--output", output, *options],
            check=True,
            capture_output=True,
        )
        (path,) = Path(output).glob("run-*/results.json")
        return {r["control"]: r for r in load(path)["results"]}


class Wave(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.before = run_cli()
        cls.after = run_cli("--remediate")
        cls.catalog = load(DATA / "catalog.json")
        cls.data = load(DATA / "orion.json")

    def test_samples_reproduce(self):
        with TemporaryDirectory() as folder:
            generate(Path(folder))
            self.assertEqual(len(list(SAMPLES.iterdir())), 8)
            for sample in SAMPLES.iterdir():
                self.assertEqual(
                    sample.read_bytes(),
                    (Path(folder) / sample.name).read_bytes(),
                    sample.name,
                )

    def test_workbook_matches_cli(self):
        samples = rows("workbook")
        self.assertEqual([s["Control"] for s in samples], sorted(self.before))
        for s in samples:
            cid = s["Control"]
            self.assertEqual(s["Objective"], self.catalog["controls"][cid]["objective"])
            self.assertTrue(s["Manual procedure"] and s["Request"])
            self.assertEqual(s["Evidence"], self.before[cid]["evidence"])
            self.assertEqual(s["Baseline"], self.before[cid]["status"])
            self.assertEqual(s["After A01 fix"], self.after[cid]["status"])

    def test_access_inventory_and_retest(self):
        samples = rows("access")
        self.assertEqual([s["Control"] for s in samples], ["CTL01", "CTL02", "CTL06"])
        for s in samples:
            cid = s["Control"]
            self.assertEqual(s["Person"], self.data["access"][s["Account"]]["person"])
            self.assertEqual(s["Person"], self.before[cid]["person"])
            self.assertEqual(s["Evidence"], self.before[cid]["evidence"])
            self.assertEqual(s["Finding"], self.before[cid]["status"])
            self.assertEqual(s["Retest"], self.after[cid]["status"])
            self.assertEqual(s["After"], str(self.after[cid]["observed"]))

    def test_requests_and_readiness(self):
        baseline = [s for s in rows("requests") if s["Case"] == "Baseline"]
        self.assertEqual([s["Control"] for s in baseline], sorted(self.before))
        for s in baseline:
            cid = s["Control"]
            r = self.before[cid]
            self.assertEqual(s["Candidate CC"], self.catalog["controls"][cid]["soc2"])
            for field in ("Owner", "Subject", "Evidence", "Source", "Receipt"):
                self.assertEqual(s[field], r[field.lower()])
            self.assertEqual(s["Result"], r["status"])
            e = self.data["evidence"][s["Evidence"]]
            expected = (
                "Awaiting upload"
                if e["value"] is None
                else ("Reviewed" if e["reviewed"] else "Pending review")
            )
            self.assertEqual(s["Review"], expected)

    def test_stale_drill(self):
        import json

        scenario = load(DATA / "orion.json")
        scenario["evidence"]["E13"]["date"] = "2026-12-14"
        with TemporaryDirectory() as folder:
            path = Path(folder) / "stale.json"
            path.write_text(json.dumps(scenario))
            result = run_cli("--scenario", path)["CTL03"]
        (sample,) = [s for s in rows("requests") if s["Case"] == "Stale drill"]
        self.assertEqual(
            (sample["Evidence"], sample["Receipt"], sample["Result"]),
            (result["evidence"], result["receipt"], result["status"]),
        )
        self.assertEqual(
            (sample["Review"], sample["Result"]), ("Refresh required", "UNKNOWN")
        )

    def test_risk_traceability(self):
        samples = rows("risks")
        self.assertEqual([s["Risk"] for s in samples], sorted(self.catalog["risks"]))
        for s in samples:
            rid = s["Risk"]
            self.assertIn(s["Owner"], self.data["people"])
            self.assertEqual(s["Clause"], self.catalog["risks"][rid]["obligation"])
            controls = {
                k: c for k, c in self.catalog["controls"].items() if c["risk"] == rid
            }
            self.assertEqual(
                set(s["Assets"].split(", ")), {c["asset"] for c in controls.values()}
            )
            self.assertEqual(
                s["Baseline findings"].split(", "),
                [
                    f"{cid} {self.before[cid]['status']} ({self.before[cid]['evidence']})"
                    for cid in controls
                ],
            )
            for field in ("Inherent", "Residual"):
                likelihood, impact, score = map(int, re.findall(r"\d+", s[field]))
                self.assertTrue(1 <= likelihood <= 5 and 1 <= impact <= 5)
                self.assertEqual(likelihood * impact, score)

    def test_catalog(self):
        catalog = (SAMPLES.parent / "README.md").read_text()
        self.assertEqual(
            re.findall(r"^M(\d\d) \|", catalog, re.MULTILINE), [f"{i:02}" for i in range(1, 31)]
        )
        roadmap = (ROOT / "docs/roadmap.md").read_text()
        self.assertIn("The initial release remains M01–M14.", catalog)
        for i in range(15, 25):
            intake = "15-19" if i < 20 else "20-21" if i < 22 else "22-23" if i < 24 else "24"
            entries = [r for r in roadmap.splitlines() if r.startswith(f"| M{i} |")]
            self.assertEqual(len(entries), 1)
            self.assertTrue(entries[0].endswith("| Extended development | Scoped |"))
            name = entries[0].split(" | ")[1]
            self.assertNotEqual(name, "Awaiting requirement")
            self.assertIn(
                f"M{i} | [{name}](../product/GHM-{intake}-intake.md)"
                " | Extended development | Scoped | Pending", catalog.splitlines()
            )
        agent = [r for r in roadmap.splitlines() if r.startswith("| M25 |")]
        self.assertEqual(len(agent), 1)
        self.assertTrue(agent[0].endswith("| Extended development | Implemented |"))
        self.assertIn(
            "M25 | [Local agent governance](../../development/agent/demo.py)"
            " | Extended development | Implemented | Local demo only", catalog.splitlines()
        )
        for i, target in ((26, "../roadmap.md"), (27, "../roadmap.md#m27-review-design")):
            rows = [r for r in roadmap.splitlines() if r.startswith(f"| M{i} |")]
            self.assertEqual(len(rows), 1)
            self.assertTrue(rows[0].endswith("| Extended development | Scoped |"))
            name = rows[0].split(" | ")[1]
            self.assertNotEqual(name, "Awaiting requirement")
            self.assertIn(
                f"M{i} | [{name}]({target}) | Extended development | Scoped | Pending",
                catalog.splitlines(),
            )
        for i in range(28, 31):
            self.assertIn(f"| M{i} | Awaiting requirement | TBD | TBD | Unknown |",
                          roadmap.splitlines())
            self.assertIn(f"M{i} | — | — | Unknown | —", catalog)

    def test_relative_links(self):
        for page in [ROOT / "README.md", *(ROOT / "docs").rglob("*.md")]:
            for href in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                if "://" in href or href.startswith("#"):
                    continue
                target = (page.parent / unquote(href.split("#")[0])).resolve()
                self.assertTrue(
                    target.is_relative_to(ROOT) and target.is_file(), (page, href)
                )

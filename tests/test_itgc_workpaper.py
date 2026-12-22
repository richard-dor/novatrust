import csv
import unittest
from collections import Counter
from pathlib import Path

from novatrust.contracts import DATA, load
from novatrust.core import evaluate

ROOT = Path(__file__).resolve().parents[1] / "docs/capabilities"


def sheet(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class WorkpaperTests(unittest.TestCase):
    def test_decisions_and_retest(self):
        data = load(DATA / "orion.json")
        before = evaluate(data)
        data["evidence"]["E11"]["value"] = False
        after = evaluate(data)
        for report, expected in ((before, (6, 3, 1)), (after, (7, 2, 1))):
            self.assertEqual(report["storage_change"], "BLOCK")
            counts = Counter(r["status"] for r in report["results"])
            self.assertEqual(tuple(counts[k] for k in ("PASS", "FAIL", "UNKNOWN")), expected)
        for row, book, old, new in zip(sheet("itgc/sampling.csv"), sheet("samples/workbook.csv"),
                                       before["results"], after["results"], strict=True):
            self.assertEqual((row["Control"], row["Evidence"], row["Subject"]),
                             (old["control"], old["evidence"], old["subject"]))
            for key in ("Control", "Evidence", "Baseline"):
                self.assertEqual(row[key], book[key])
            self.assertTrue(row["Selection rationale"] and row["Pass condition"])
            observed = {None: "missing", True: "true", False: "false"}[old["observed"]]
            self.assertEqual(row["Observed Boolean"], observed)
            self.assertEqual(row["Expected Boolean"], "false" if old["control"] == "CTL01" else "true")
            self.assertEqual((row["Baseline"], row["Retest"]), (old["status"], new["status"]))

    def test_open_items(self):
        findings = sheet("itgc/findings.csv")
        report = evaluate(load(DATA / "orion.json"))
        expected = [(r["control"], r["evidence"], r["owner"]) for r in report["results"]
                    if r["status"] != "PASS"]
        self.assertEqual([(r["Control"], r["Evidence"], r["Owner"]) for r in findings], expected)
        self.assertEqual([(r["Finding"], r["Retest"], r["Disposition"]) for r in findings], [
            ("F01", "PASS", "SAMPLE_RETEST_ONLY"), ("F02", "FAIL", "OPEN"),
            ("F03", "FAIL", "OPEN"), ("G01", "UNKNOWN", "EVIDENCE_GAP"),
        ])

import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs/capabilities"


class UnderwritingTests(unittest.TestCase):
    def test_risk_trace(self):
        memo = (ROOT / "M06.md").read_text()
        rows = [line.split(" | ") for line in memo.splitlines() if line.startswith("| R")]
        observed = {r[0].strip("| "): re.findall(r"(CTL\d+) (PASS|FAIL|UNKNOWN) (E\d+)", r[1])
                    for r in rows if re.fullmatch(r"\| R\d+", r[0])}
        with (ROOT / "samples/risks.csv").open(newline="") as stream:
            expected = {r["Risk"]: re.findall(r"(CTL\d+) (PASS|FAIL|UNKNOWN) \((E\d+)\)",
                                               r["Baseline findings"]) for r in csv.DictReader(stream)}
        self.assertEqual(sum(map(len, expected.values())), 10)
        self.assertEqual(observed, expected)

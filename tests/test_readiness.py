import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs/capabilities"


class ReadinessTests(unittest.TestCase):
    def test_policy_coverage(self):
        with (ROOT / "samples/requests.csv").open() as source:
            reference = {r["Control"]: r["Candidate CC"] for r in csv.DictReader(source)}
        policies = [line.split(" | ") for line in (ROOT / "saas/README.md").read_text().splitlines()
                    if " | CTL" in line]
        self.assertEqual(len(policies), 10)
        self.assertEqual({p[1]: p[2] for p in policies}, reference)
        self.assertEqual(len({p[0] for p in policies}), 10)
        for policy in policies:
            self.assertEqual(len(policy), 6)
            self.assertTrue(all(policy))

    def test_plan_has_no_claimed_completion(self):
        with (ROOT / "saas/tracker.csv").open() as source:
            rows = list(csv.DictReader(source))
        self.assertEqual([int(r["Day"]) for r in rows], list(range(1, 31)))
        self.assertEqual([r["Control"] for r in rows],
                         [f"CTL{i:02}" for i in range(1, 11)] * 3)
        self.assertEqual(len({r["Deliverable"] for r in rows}), 30)
        for row in rows:
            self.assertTrue(row["Owner"])
            self.assertEqual(row["Status"], "Planned")
            self.assertFalse(row["Deliverable"].startswith(("=", "+", "-", "@")))

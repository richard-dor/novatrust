import re
import unittest
from datetime import date
from pathlib import Path

BRIEF = Path(__file__).resolve().parents[1] / "docs/capabilities/valuation.md"


class ValuationTests(unittest.TestCase):
    def test_ratings_and_critical_set(self):
        rows = [line.split(" | ") for line in BRIEF.read_text().splitlines()
                if re.match(r"^V\d+ \|", line)]
        self.assertEqual([r[0] for r in rows], [f"V{i:02}" for i in range(1, 11)])
        self.assertEqual(len({r[1] for r in rows}), 10)
        critical = []
        for key, scenario, likelihood, impact, score, owner, action in rows:
            self.assertTrue(all(s.strip() for s in (scenario, owner, action)))
            for rating in (likelihood, impact):
                self.assertIn(int(rating), range(1, 6))
            self.assertEqual(int(score), int(likelihood) * int(impact))
            if int(score) >= 16:
                critical.append(key)
        self.assertEqual([int(row[4]) for row in rows[:2]], [20, 20])
        self.assertIn("V01 and V02 both score 20", BRIEF.read_text())
        self.assertEqual(critical, ["V01", "V02"])

    def test_bounded_decision(self):
        decision = BRIEF.read_text().split("## Fictional decision record · V07 only")[1]
        start, expiry, review = map(date.fromisoformat,
                                    re.findall(r"\d{4}-\d{2}-\d{2}", decision))
        self.assertLess(start, review)
        self.assertLess(review, expiry)
        self.assertIn("residual score of 6", decision)
        self.assertIn("V07 | Flood map outage delays manual research | 2 | 3 | 6 |",
                      BRIEF.read_text())

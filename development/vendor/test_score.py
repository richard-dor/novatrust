import unittest
from score import read, score


class Scoring(unittest.TestCase):
    def setUp(self):
        self.q = read("questions.csv")
        self.a = [dict(q, rating="YES") for q in self.q]

    def test_thresholds(self):
        for n, expected in [(0, "approve"), (2, "approve"), (3, "approve with conditions"),
                            (6, "approve with conditions"), (7, "reject")]:
            rows = [a.copy() for a in self.a]
            for r in [r for r in rows if r["criticality"] == "standard"][:n]:
                r["rating"] = "NO"
            self.assertEqual(score(self.q, rows), (100 - 5*n, 100, expected))
            self.assertEqual(score(self.q, rows), score(self.q, rows[::-1]))

    def test_overrides(self):
        for value in ["NO", "UNSUPPORTED", "CONFLICT", "UNKNOWN"]:
            self.a[0]["rating"] = value
            self.assertEqual(score(self.q, self.a)[2],
                             "approve with conditions" if value == "UNKNOWN" else "reject")

    def test_incomplete(self):
        for rows in [[], self.a[:-1], self.a[:-1]+self.a[:1],
                     [dict(r, rating="NA") for r in self.a]]:
            with self.assertRaises(ValueError):
                score(self.q, rows)
        self.q[0]["weight"] = "0"
        with self.assertRaises(ValueError):
            score(self.q, self.a)

    def test_criticality(self):
        self.q[0]["criticality"] = "standard"
        with self.assertRaises(ValueError):
            score(self.q, self.a)

    def test_missing(self):
        self.assertEqual(score(self.q, [dict(r, rating="UNKNOWN") for r in self.a]),
                         (0, 0, "reject"))

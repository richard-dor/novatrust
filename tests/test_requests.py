import unittest
from collections import Counter

from novatrust.contracts import DATA, load
from novatrust.requests import register


class RequestTests(unittest.TestCase):
    def setUp(self):
        self.data = load(DATA / "orion.json")

    def test_distinct_requests_and_due_dates(self):
        rows = register(self.data)
        self.assertEqual(len(rows), 40)
        for key in ("id", "request"):
            self.assertEqual(len({r[key] for r in rows}), 40)
        self.assertEqual(Counter(r["control"] for r in rows),
                         {f"CTL{i:02}": 4 for i in range(1, 11)})
        for row in rows:
            self.assertIn(row["owner"], self.data["people"])
            if row["type"] != "sample":
                self.assertFalse(row["late"])
                self.assertIsNone(row["sample_result"])
                self.assertEqual(row["review"], "missing")

    def test_dispositions(self):
        rows = {r["evidence"]: r for r in register(self.data)}
        for key, expected in {
            "E11": ("ready", "FAIL", False),
            "E12": ("rejected", "FAIL", True),
            "E15": ("pending", "PASS", True),
            "E20": ("missing", "UNKNOWN", True),
        }.items():
            row = rows[key]
            self.assertEqual((row["review"], row["sample_result"], row["late"]), expected)
        self.assertFalse(rows["E12"]["checks"]["unchanged"])
        self.assertFalse(rows["E15"]["checks"]["reviewed"])

    def test_stale_absent_and_mismatched(self):
        item = self.data["evidence"]["E11"]
        item["date"] = "2026-12-14"
        self.assertEqual(register(self.data)[0]["review"], "rejected")
        item["account"] = "A02"
        with self.assertRaises(ValueError):
            register(self.data)
        del self.data["evidence"]["E11"]
        self.assertEqual(register(self.data)[0]["review"], "missing")

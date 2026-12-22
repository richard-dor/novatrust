import unittest

from jsonschema import ValidationError

from development.enclave.reconcile import SAMPLE, review
from novatrust.contracts import load


class EnclaveTests(unittest.TestCase):
    def setUp(self):
        self.data = load(SAMPLE)

    def statuses(self):
        return {r["requirement"]: r["status"] for r in review(self.data)["rows"]}

    def test_expected_gaps(self):
        self.assertEqual(self.statuses(), {
            "A1": "PASS", "A2": "PASS", "A3": "FAIL", "A4": "PASS",
            "L1": "PASS", "L2": "PASS", "L3": "UNKNOWN", "L4": "FAIL",
        })

    def test_assignment_and_mode(self):
        ca = self.data["resources"][0]
        for change in ({"scope": "subset"}, {"mode": "reportOnly"}, {"mode": "disabled"}):
            ca.update(scope="staff", mode="enabled")
            ca.update(change)
            self.assertEqual(self.statuses()["A1"], "FAIL")

    def test_numeric_boundaries_and_disabled_lock(self):
        settings = self.data["resources"][1]["settings"]
        for value, expected in [(0, "FAIL"), (15, "PASS"), (16, "FAIL"), (None, "UNKNOWN")]:
            settings["lockMinutes"] = value
            self.assertEqual(self.statuses()["A3"], expected)
            if value in (0, None):
                self.assertEqual(self.statuses()["A4"], expected)
        self.data["resources"][2]["settings"]["retentionDays"] = 179
        self.assertEqual(self.statuses()["L1"], "FAIL")

    def test_missing_and_duplicated_resource(self):
        rows = self.data["resources"]
        rows.pop()
        self.assertEqual(self.statuses()["L1"], "UNKNOWN")
        rows.append(rows[0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            review(self.data)

    def test_invalid_source(self):
        for edit in ({"synthetic": False}, {"tenant": "OTHER"}, {"date": "2026-12-14"}):
            with self.assertRaises(ValidationError):
                review(self.data | edit)
        self.data["resources"][1]["settings"]["lockMinutes"] = True
        with self.assertRaises(ValidationError):
            review(self.data)

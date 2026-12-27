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

    def test_evidence_explains_matching_value_with_wrong_assignment(self):
        self.data["resources"][0].update(scope="subset", mode="reportOnly")
        row = review(self.data)["rows"][0]
        self.assertEqual(row["expected"], row["observed"])
        self.assertEqual(row["status"], "FAIL")
        self.assertEqual(row["policy"], {"expected_scope": "staff", "scope": "subset",
                                         "expected_mode": "enabled", "mode": "reportOnly"})

    def test_missing_and_disabled_policy_context(self):
        self.data["resources"][1]["settings"]["lockMinutes"] = 0
        self.data["resources"].pop()
        rows = review(self.data)["rows"]
        self.assertTrue(rows[3]["observed"])
        self.assertEqual(rows[3]["lockMinutes"], 0)
        self.assertEqual(rows[3]["status"], "FAIL")
        self.assertIsNone(rows[4]["policy"]["scope"])
        self.assertIsNone(rows[4]["policy"]["mode"])
        self.assertEqual(rows[4]["status"], "UNKNOWN")

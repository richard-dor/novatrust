import unittest
from dataclasses import replace
from datetime import date

from development.support.workpaper import REVIEWS, render


class SupportAssurance(unittest.TestCase):
    def test_shared_references_and_missing_evidence(self):
        report = render()
        self.assertEqual(report, render())
        self.assertIn("SYS008 Customer support and onboarding", report)
        self.assertIn("REPO005 orion-ai-assistant", report)
        self.assertIn("P015", report)
        self.assertEqual(report.count("UNKNOWN"), 5)
        self.assertNotIn("PASS", report)
        for i in range(1, 6):
            for kind in "CREFT":
                self.assertEqual(report.count(f"SYS008-DRAFT-{kind}{i:02}"), 3)
        for function in ("GOVERN", "MAP", "MEASURE", "MANAGE"):
            self.assertIn(f"→ {function} (candidate)", report)

    def test_invalid_records(self):
        for field, value, reason in (
            ("system", "SYS001", "inconsistent system"),
            ("evidence", " ", "missing evidence"),
            ("edition", "draft", "stale"),
            ("function", "MEASURE", "changed scope"),
            ("status", "reviewed", "unsupported mapping"),
            ("decision", "accepted", "unapproved"),
        ):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, reason):
                render((replace(REVIEWS[0], **{field: value}), *REVIEWS[1:]))
        for records in (REVIEWS[1:], (REVIEWS[1], *REVIEWS[1:])):
            with self.assertRaisesRegex(ValueError, "missing, duplicated"):
                render(records)

    def test_classification_requires_review(self):
        with self.assertRaisesRegex(ValueError, "legal review"):
            render(classification="Automatically exempt")
        with self.assertRaisesRegex(ValueError, "legal review"):
            render(as_of=date(2027, 1, 1))

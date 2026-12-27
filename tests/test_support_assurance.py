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


class SupportCatalog(unittest.TestCase):
    def test_catalog_matches_workpaper(self):
        from development.support.catalog import catalog
        from novatrust.control_catalog import validate_catalog

        data = catalog()
        self.assertEqual(data["sources"][0]["retrieved"], "2026-12-25")
        self.assertTrue(all(r["effective"] == "2026-12-25" for r in data["implementations"]))
        summary = validate_catalog(data, export=True)
        self.assertEqual(summary["objective_ids"], 5)
        self.assertEqual(summary["reviewed_mappings"], 0)
        report = render()
        self.assertEqual(len({p["steps"][1] for p in data["procedures"]}), 5)
        for row, objective, procedure in zip(REVIEWS, data["objectives"], data["procedures"], strict=True):
            self.assertIn(objective["id"], report)
            self.assertEqual(objective["statement"], row.control)
            self.assertEqual(objective["owner"], "P015")
            self.assertEqual(procedure["subject"], "SYS008")
            self.assertEqual(procedure["implementation"], objective["id"] + "-IMP@1")
            self.assertEqual(procedure["evidence_contract"],
                             f"SYS008-DRAFT-E{row.number:02} {row.evidence}")
            self.assertEqual(procedure["mode"], "manual")

    def test_wrong_procedure_subject(self):
        from development.support.catalog import catalog
        from novatrust.control_catalog import Invalid, validate_catalog

        data = catalog()
        self.assertEqual(data["sources"][0]["retrieved"], "2026-12-25")
        self.assertTrue(all(r["effective"] == "2026-12-25" for r in data["implementations"]))
        data["procedures"][0]["subject"] = "SYS001"
        with self.assertRaisesRegex(Invalid, "subject_mismatch"):
            validate_catalog(data, export=True)


class LegalScreen(unittest.TestCase):
    def test_amendment_and_placement(self):
        from development.support.workpaper import DATES, SOURCES

        text = render()
        for expected in ("2026/1744", "02024R1689-20260727", "2 December 2027",
                         "2 August 2028", "2 December 2026", "Placement is unknown"):
            self.assertIn(expected, text)
        self.assertNotIn("2 August 2027", text)
        self.assertIn("EU screen · 2026-12-26", text)
        with self.assertRaisesRegex(ValueError, "legal review"):
            render(dates=DATES[:-1] + (("Annex I", "2 August 2027"),))
        with self.assertRaisesRegex(ValueError, "legal review"):
            render(sources=SOURCES[:1])

    def test_proposed_tenant_boundary(self):
        from development.support.workpaper import check_context

        check_context("A", "A")
        for left, right in (("A", "B"), (None, None), ("", ""), ("A", None)):
            with self.assertRaisesRegex(ValueError, "tenant"):
                check_context(left, right)


class ScopeIntegrity(unittest.TestCase):
    def test_exact_review_identifiers(self):
        for number in (True, 1.0):
            with self.subTest(number=number), self.assertRaises(ValueError):
                render((replace(REVIEWS[0], number=number), *REVIEWS[1:]))

    def test_case_context(self):
        from development.support.workpaper import check_case_context

        check_case_context("A", "A", "case-1", "case-1")
        for args in (("A", "B", "1", "1"), ("A", "A", "1", "2"),
                     ("A", "A", "", ""), ("A", "A", None, None),
                     (" A", " A", "1", "1"), ("A", "A", "1\n", "1\n")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                check_case_context(*args)

    def test_scope_exclusions_visible(self):
        self.assertIn("No payments, account changes or eligibility decisions", render())

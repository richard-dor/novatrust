import unittest
from datetime import date

from jsonschema import ValidationError

from novatrust.contracts import DATA, load
from novatrust.core import AS_OF
from novatrust.plan import assess, fingerprint


class PlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = load(DATA / "storage-plan.json")
        self.approval = load(DATA / "storage-decision.json")

    def test_lifecycle(self):
        self.assertEqual(assess(self.plan, AS_OF)["decision"], "BLOCK")
        self.assertEqual(assess(self.plan, AS_OF, self.approval)["rules"],
                         {"CTL03": "ALLOW", "CTL04": "EXCEPTION", "CTL05": "ALLOW"})
        self.assertEqual(assess(self.plan, date(2026, 12, 16), self.approval)["decision"], "BLOCK")
        self.assertEqual(assess(dict(self.plan, private=True), AS_OF)["decision"], "ALLOW")

    def test_decision_boundaries(self):
        for change in ({"owner": "P007"}, {"approved": False}, {"rule": "CTL03"},
                       {"digest": "wrong"}):
            with self.subTest(change=change):
                result = assess(self.plan, AS_OF, self.approval | change)
                self.assertEqual(result["decision"], "BLOCK")

    def test_plan_drift_and_multiple_failures(self):
        self.plan["logging"] = False
        changed = assess(self.plan, AS_OF, self.approval)
        self.assertEqual(changed["rules"]["CTL04"], "BLOCK")
        self.approval["digest"] = fingerprint(self.plan)
        scoped = assess(self.plan, AS_OF, self.approval)
        self.assertEqual(scoped["rules"]["CTL04"], "EXCEPTION")
        self.assertEqual(scoped["decision"], "BLOCK")

    def test_owner_cannot_waive_logging(self):
        plan = self.plan | {"private": True, "logging": False}
        waiver = self.approval | {"rule": "CTL05", "digest": fingerprint(plan)}
        self.assertEqual(assess(plan, AS_OF, waiver)["decision"], "BLOCK")

    def test_unknown_never_waived(self):
        self.plan["private"] = None
        self.approval["digest"] = fingerprint(self.plan)
        self.assertEqual(assess(self.plan, AS_OF, self.approval)["decision"], "BLOCK")

    def test_reject_inline_authority_and_malformed_data(self):
        for change in ({"approved": True}, {"logging": 1}, {"asset": "SYS001"}):
            with self.assertRaises(ValidationError):
                assess(self.plan | change, AS_OF)
        with self.assertRaises(ValidationError):
            assess(self.plan, AS_OF, self.approval | {"expires": "2026-02-30"})
        del self.plan["encrypted"]
        with self.assertRaises(ValidationError):
            assess(self.plan, AS_OF)

    def test_exception_cannot_apply_before_issue(self):
        prior = date(2026, 12, 14)
        self.assertEqual(assess(self.plan, prior, self.approval)["decision"], "BLOCK")

    def test_empty_reversed_and_missing_interval(self):
        for issued in ("2026-12-16", "2026-12-17"):
            with self.subTest(issued=issued), self.assertRaisesRegex(ValueError, "interval"):
                assess(self.plan, AS_OF, self.approval | {"issued": issued})
        del self.approval["issued"]
        with self.assertRaises(ValidationError):
            assess(self.plan, AS_OF, self.approval)

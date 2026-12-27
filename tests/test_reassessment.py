import json
import unittest
from copy import deepcopy
from datetime import date

from jsonschema import ValidationError

from development.reassessment.review import ROOT, compare, read_fixture, report

TODAY = date(2026, 12, 15)


class ReassessmentTests(unittest.TestCase):
    def setUp(self):
        self.scope, self.first, self.last = [
            json.loads((ROOT / name).read_text())["M21"]
            for name in ("inventory.json", "baseline.json", "retest.json")
        ]

    def review(self, *decisions):
        return compare("M21", self.scope, self.first, self.last, TODAY, decisions)

    def test_inventory_and_residuals(self):
        aws, guest = report()["reviews"]
        self.assertEqual([(f["asset"], f["rule"], f["state"], f["due"])
                          for f in aws["findings"]], [
            ("AWS01", "PATCH", "CLOSED", "2027-01-09"),
            ("AWS02", "PATCH", "OPEN", "2027-01-14"),
            ("AWS02", "SUPPORT", "OPEN", "2027-03-10"),
        ])
        self.assertEqual(aws["findings"][0]["closure_source"], "AWS-R")
        for result, rates in [(aws, [50, 50]), (guest, [25, 50])]:
            self.assertEqual([result[k]["pass_percent"] for k in ("baseline", "retest")], rates)
        self.assertEqual(guest["retest"]["unknown"], 1)
        self.assertEqual([(f["rule"], f["state"]) for f in guest["findings"]],
                         [("AUDIT", "CLOSED"), ("IDLE", "OPEN")])

    def test_idempotent_and_order_independent(self):
        original = deepcopy(self.last)
        expected = self.review()
        self.assertEqual(self.last, original)
        self.last["records"].reverse()
        self.assertEqual(self.review(), expected)
        self.assertEqual(report(), report())

    def test_unknown_and_missing_cannot_close(self):
        for result in ("error", "unknown", "notchecked"):
            self.last["records"][0]["result"] = result
            self.assertEqual(self.review()["findings"][0]["state"], "OPEN")
        self.last["records"].pop(0)
        output = self.review()
        self.assertFalse(output["complete"])
        self.assertIsNone(output["findings"][0]["closure_source"])
        self.assertEqual(output["retest"]["missing"], 1)
        self.assertEqual(output["retest"]["pass_percent"], 25)

    def test_partial_population_blocks_other_closures(self):
        self.last["records"].pop()
        self.assertEqual(self.review()["findings"][0]["state"], "OPEN")

    def test_incomparable_or_replayed(self):
        for key, value in (("profile", "other"), ("edition", "v2"), ("date", "2026-12-14"),
                           ("date", "2026-12-16"), ("id", "LAB-B")):
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                compare("M21", self.scope, self.first, self.last | {key: value}, TODAY)
        self.first["date"] = "2026-10-01"
        with self.assertRaises(ValueError):
            self.review()

    def test_bad_bindings_and_duplicate_keys(self):
        for change in ({"asset": "OTHER"}, {"rule": "BAD"}, {"result": "unsupported"},
                       {"result": "pass", "approved": True}):
            with self.subTest(change=change), self.assertRaises((ValidationError, ValueError)):
                scan = deepcopy(self.last)
                scan["records"][0].update(change)
                compare("M21", self.scope, self.first, scan, TODAY)
        self.last["records"].append(dict(self.last["records"][0], result="fail"))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.review()

    def test_exception_cannot_close_or_transfer(self):
        row = self.review()["findings"][1]
        decision = dict(binding=row["binding"], finding=row["id"], reviewer="P006",
                        reason="Synthetic review exercise",
                        approved=True, expires="2026-12-16")
        for edit, expected in [({}, "ACTIVE"), ({"approved": False}, "UNAPPROVED"),
                               ({"reviewer": "P003"}, "UNAPPROVED"),
                               ({"expires": "2026-12-15"}, "EXPIRED")]:
            row = self.review(decision | edit)["findings"][1]
            self.assertEqual((row["exception"], row["state"]), (expected, "OPEN"))
        with self.assertRaises(ValueError):
            self.review(decision, decision)
        with self.assertRaises(ValueError):
            self.review(decision | {"finding": "MISSING"})

    def test_digest_mismatch(self):
        with self.assertRaisesRegex(ValueError, "integrity"):
            read_fixture("retest.json", "0" * 64)
        with self.assertRaisesRegex(ValueError, "unexpected fixture"):
            read_fixture("../retest.json", "0" * 64)

    def test_owner_change_invalidates_previous_decision(self):
        row = self.review()["findings"][1]
        decision = dict(binding=row["binding"], finding=row["id"], reviewer="P006",
                        reason="Synthetic review",
                        approved=True, expires="2026-12-16")
        self.scope["assets"]["LAB01"]["owner"] = "P004"
        with self.assertRaisesRegex(ValueError, "stale disposition"):
            self.review(decision)

    def test_changed_run_rule_and_closed_decisions(self):
        closed, residual = self.review()["findings"][:2]
        for row in (closed, residual):
            decision = dict(binding=row["binding"], finding=row["id"], reviewer="P006",
                            reason="Synthetic review", approved=True, expires="2026-12-16")
            if row is residual:
                self.last["id"] = "NEW"
            with self.assertRaisesRegex(ValueError, "stale disposition"):
                self.review(decision)
        row = self.review()["findings"][1]
        self.scope["rules"][row["rule"]]["severity"] = "high"
        with self.assertRaisesRegex(ValueError, "stale disposition"):
            self.review(decision | {"binding": row["binding"]})

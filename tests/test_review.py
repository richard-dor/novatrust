import unittest
from copy import deepcopy
from datetime import date

from jsonschema import ValidationError

from novatrust.contracts import DATA, load
from novatrust.core import AS_OF
from novatrust.review import demonstration, queue


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.data = load(DATA / "orion.json")
        self.decision = load(DATA / "review-exercise.json")[0]

    def test_retest_and_reopening(self):
        stages = demonstration()
        for name, expected in {
            "baseline": {"CTL01": "OPEN", "CTL02": "OPEN"},
            "retest": {"CTL02": "TEMPORARY_EXCEPTION"},
            "expiry": {"CTL02": "REOPENED"},
        }.items():
            stage = stages[name]
            self.assertEqual(stage["storage_change"], "BLOCK")
            self.assertEqual({r["control"]: r["state"] for r in stage["items"]},
                             expected | {"CTL04": "OPEN", "CTL10": "NEEDS_EVIDENCE"})
            for row in stage["items"]:
                self.assertEqual(row["observed_status"],
                                 "UNKNOWN" if row["control"] == "CTL10" else "FAIL")

    def test_decision_cannot_follow_modified_evidence(self):
        self.data["evidence"]["E12"]["modifications"] += 1
        with self.assertRaisesRegex(ValueError, "match failure"):
            queue(self.data, AS_OF, [self.decision])

    def test_context_change_requires_fresh_review(self):
        for group, key, field, value in (
            ("systems", "SYS002", "name", "Replacement"),
            ("people", "P001", "email", "changed@orion.example"),
        ):
            with self.subTest(field=field):
                data = deepcopy(self.data)
                data[group][key][field] = value
                with self.assertRaisesRegex(ValueError, "match failure"):
                    queue(data, AS_OF, [self.decision])

    def test_role_loss_blocks_even_recomputed_digest(self):
        self.data["people"]["P001"]["role"] = "Analyst"
        row = next(r for r in queue(self.data, AS_OF)["items"] if r["control"] == "CTL02")
        self.decision["evidence_digest"] = row["evidence_digest"]
        with self.assertRaisesRegex(ValueError, "invalid authority"):
            queue(self.data, AS_OF, [self.decision])

    def test_unrelated_system_does_not_reopen(self):
        self.data["systems"]["SYS004"]["name"] = "Separate storage"
        result = queue(self.data, AS_OF, [self.decision])
        self.assertEqual(result["items"][1]["state"], "TEMPORARY_EXCEPTION")

    def test_cannot_waive_unknown_or_pass(self):
        missing = queue(self.data, AS_OF)["items"][-1]
        for key in ("CTL10", "CTL03", "CTL99"):
            decision = self.decision | dict(control=key, owner=missing["owner"],
                                            evidence_digest=missing["evidence_digest"])
            with self.assertRaises(ValueError):
                queue(self.data, AS_OF, [decision])

    def test_authority_time_and_duplicates(self):
        for edit in ({"authority": "P007"}, {"owner": "P001"}, {"issued": "2026-12-14"},
                     {"expires": "2026-12-15"}, {"issued": "2026-12-17", "expires": "2026-12-18"}):
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                queue(self.data, AS_OF, [self.decision | edit])
        with self.assertRaises(ValueError):
            queue(self.data, AS_OF, [self.decision, self.decision | {"reason": "other"}])
        with self.assertRaises(ValueError):
            queue(self.data, date(2026, 12, 14))
        with self.assertRaises(ValidationError):
            queue(self.data, AS_OF, [self.decision | {"approved": True}])
        self.data["people"]["P001"]["active"] = False
        with self.assertRaises(ValueError):
            queue(self.data, AS_OF, [self.decision])

    def test_source_and_decision_isolation(self):
        original = deepcopy(self.data)
        result = queue(self.data, AS_OF, [self.decision])
        result["items"][1]["decision"]["owner"] = "OTHER"
        self.assertEqual(self.decision["owner"], "P007")
        self.assertEqual(self.data, original)

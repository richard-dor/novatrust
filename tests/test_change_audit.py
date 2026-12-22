import unittest

from jsonschema import ValidationError

from development.changes.audit import ROOT, audit
from novatrust.contracts import load


class ChangeAuditTests(unittest.TestCase):
    def setUp(self):
        self.history = load(ROOT / "population.json")
        self.evidence = load(ROOT / "evidence.json")

    def test_seeded_expectations(self):
        report = audit(self.history, self.evidence)
        self.assertEqual(report["examined"], 7)
        self.assertEqual({r["revision"]: (r["status"], r["reasons"]) for r in report["rows"]}, {
            "V1": ("PASS", []),
            "V2": ("FAIL", ["INELIGIBLE_REVIEW"]),
            "V3": ("FAIL", ["DIRECT_PUSH"]),
            "V4": ("FAIL", ["INVALID_REVIEW"]),
            "V5": ("PASS", []),
            "V6": ("FAIL", ["TIMING_REVIEW"]),
            "V7": ("UNKNOWN", ["MISSING_PULL"]),
        })

    def test_population_integrity(self):
        for edit in ({"count": 6}, {"tip": "V6"}, {"base": "OTHER"},
                     {"end": "2026-12-01T07:00:00Z"}):
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                audit(self.history | edit, self.evidence)
        for edit in ({"before": "V0"}, {"after": "V1"}, {"pr": "PR1"},
                     {"at": "2026-12-01T00:30:00Z"}):
            history = load(ROOT / "population.json")
            history["updates"][1].update(edit)
            with self.assertRaises(ValueError):
                audit(history, self.evidence)

    def test_no_unbound_evidence(self):
        with self.assertRaises(ValueError):
            audit(self.history, self.evidence | {"PR8": self.evidence["PR1"]})
        self.evidence["PR1"]["merged"] = "V2"
        with self.assertRaises(ValueError):
            audit(self.history, self.evidence)

    def test_emergency_authority(self):
        request = self.evidence["PR5"]
        original = request["authorization"]
        for edit in ({"by": "DEV"}, {"by": "QA"}, {"approved": False},
                     {"at": "2026-12-01T05:00:00Z"}, {"revision": "OLD"}):
            request["authorization"] = original | edit
            self.assertEqual(audit(self.history, self.evidence)["rows"][4]["status"], "FAIL")
        request["authorization"] = None
        self.assertEqual(audit(self.history, self.evidence)["rows"][4]["status"], "UNKNOWN")

    def test_retrospective_boundaries(self):
        self.evidence["PR5"]["review"] = None
        result = audit(self.history, self.evidence)["rows"][4]
        self.assertEqual(result["reasons"], ["OVERDUE_REVIEW"])
        self.history["observed"] = "2026-12-02T04:59:59Z"
        self.assertEqual(audit(self.history, self.evidence)["rows"][4]["status"], "UNKNOWN")

    def test_missing_identity_and_invalid_approval(self):
        del self.history["identities"]["QA"]
        self.assertEqual(audit(self.history, self.evidence)["rows"][0]["status"], "UNKNOWN")
        self.evidence["PR1"]["review"]["approved"] = "yes"
        with self.assertRaises(ValidationError):
            audit(self.history, self.evidence)

    def test_emergency_reviewer_cannot_authorize_via_alias(self):
        self.history["identities"]["SECOND"] = "P002"
        self.history["reviewers"].append("P002")
        self.evidence["PR5"]["review"]["by"] = "SECOND"
        row = audit(self.history, self.evidence)["rows"][4]
        self.assertEqual((row["status"], row["reasons"]), ("FAIL", ["INELIGIBLE_REVIEW"]))

    def test_do_not_truncate_late_reviews_to_deadline(self):
        decision = self.evidence["PR5"]["review"]
        decision["at"] = "2026-12-02T05:00:00.0000001Z"
        with self.assertRaises(ValidationError):
            audit(self.history, self.evidence)
        decision["at"] = "2026-12-02T05:00:00.000001Z"
        self.assertEqual(audit(self.history, self.evidence)["rows"][4]["status"], "FAIL")

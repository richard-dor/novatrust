import unittest
from copy import deepcopy

from novatrust.contracts import DATA, load
from novatrust.resubmission import resubmit


class ResubmissionTests(unittest.TestCase):
    def setUp(self):
        self.data = load(DATA / "orion.json")
        self.new = self.data["evidence"]["E12"] | {"modifications": 0}
        self.request = "CTL02-sample"
        pending = resubmit(self.data, self.request, self.new)
        self.qa = dict(reviewer="P006", binding=pending["binding"], reason="Fictional QA test")

    def test_quality_does_not_clear_control_failure(self):
        original = deepcopy(self.data)
        result = resubmit(self.data, self.request, self.new, self.qa)
        stages = [result[key] for key in ("before", "submitted", "after")]
        self.assertEqual([s["review"] for s in stages], ["rejected", "pending", "ready"])
        self.assertEqual([s["late"] for s in stages], [True, True, False])
        self.assertEqual([s["sample_result"] for s in stages], ["FAIL"] * 3)
        result["original"]["value"] = True
        result["decision"]["reviewer"] = "OTHER"
        self.assertEqual(self.data, original)
        self.assertEqual(self.qa["reviewer"], "P006")
        self.assertFalse(self.new["reviewed"])

    def test_no_transfer_or_inline_review(self):
        for edit in ({"reviewed": True}, {"value": True}, {"account": "A01"},
                     {"modifications": 1}):
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                resubmit(self.data, self.request, self.new | edit, self.qa)
        with self.assertRaises(ValueError):
            resubmit(self.data, "CTL02-design", self.new)
        with self.assertRaises(ValueError):
            resubmit(self.data, self.request, self.new, self.qa | {"reviewer": "P007"})

    def test_rejected_replacement_cannot_receive_qa(self):
        stale = self.new | {"date": "2026-12-14"}
        result = resubmit(self.data, self.request, stale)
        self.assertEqual(result["after"]["review"], "rejected")
        with self.assertRaisesRegex(ValueError, "ineligible submission"):
            resubmit(self.data, self.request, stale, self.qa | {"binding": result["binding"]})

    def test_first_delivery_after_absence(self):
        item = self.data["evidence"].pop("E12")
        result = resubmit(self.data, self.request, self.new)
        self.assertIsNone(result["original"])
        self.assertEqual(result["before"]["review"], "missing")
        self.assertEqual(result["after"]["review"], "pending")
        with self.assertRaisesRegex(ValueError, "stale decision"):
            resubmit(self.data, self.request, self.new, self.qa)
        self.assertEqual(item["modifications"], 1)

import unittest

from jsonschema import ValidationError

from development.consolidation.worklist import ROOT, consolidate, fingerprint
from novatrust.contracts import load


class ConsolidationTests(unittest.TestCase):
    def setUp(self):
        self.rows = load(ROOT / "requests.json")
        self.reviews = load(ROOT / "reviews.json")

    def test_lineage_and_split(self):
        result = consolidate(self.rows, self.reviews)
        self.assertEqual((result["before"], result["after"]), (9, 7))
        self.assertEqual([sorted(o["id"] for o in ask["origins"]) for ask in result["asks"]],
                         [["H1"], ["H2"], ["H3"], ["I1", "S1"], ["I2", "S2"], ["I3"], ["S3"]])
        self.assertEqual(consolidate(self.rows[::-1], self.reviews), result)
        self.assertEqual(consolidate(self.rows, [])["after"], 9)

    def test_review_cannot_override_collection_boundary(self):
        for edit in ({"period": "2026-10"}, {"hours": 4}, {"artifact": "EXIT_TICKET"},
                     {"audience": "RESTRICTED"}):
            rows = [self.rows[0] | edit, self.rows[1]]
            decision = self.reviews[0] | {"digest": fingerprint(rows)}
            self.assertEqual(consolidate(rows, [decision])["after"], 2)

    def test_stale_or_untrusted_review(self):
        for edit in ({"reviewer": "P007"}, {"split": ["H1"]}, {"digest": "old"},
                     {"ids": ["I1", "MISSING"]}):
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                consolidate(self.rows, [self.reviews[0] | edit])
        with self.assertRaises(ValueError):
            consolidate(self.rows, self.reviews + [self.reviews[0] | {"reason": "duplicate"}])

    def test_bad_bindings(self):
        for edit in ({"id": "I1"}, {"scope": "SYS004"}, {"owner": "P001"},
                     {"hours": 0}, {"period": "2026-13"}):
            with self.subTest(edit=edit), self.assertRaises((ValidationError, ValueError)):
                consolidate([self.rows[0] | edit, self.rows[1]], [])

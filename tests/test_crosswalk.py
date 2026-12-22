import unittest
from unittest.mock import patch

from novatrust.contracts import DATA, load
from novatrust.crosswalk import crosswalk


class CrosswalkTests(unittest.TestCase):
    def setUp(self):
        self.data = load(DATA / "orion.json")

    def test_direction_and_distinct_counts(self):
        result = crosswalk(self.data)
        self.assertEqual((result["distinct_controls"], result["candidate_links"],
                          result["distinct_targets"]), (10, 40, 36))
        self.assertEqual(result["current_observations"], 9)
        self.assertEqual(result["verified_reuse"], 0)
        self.assertEqual(result["reviewed_links"], 0)
        self.assertEqual({(r["framework"], r["reference"]): r["controls"]
                          for r in result["repeated_targets"]}, {
            ("iso27001", "A.8.15"): ["CTL05", "CTL10"],
            ("iso27001", "A.8.24"): ["CTL03", "CTL07"],
            ("soc2", "CC6.1"): ["CTL03", "CTL06"],
            ("soc2", "CC7.2"): ["CTL05", "CTL10"],
        })
        self.assertEqual(result["matrix"][4]["local_result"], "PASS")
        self.assertEqual(result["matrix"][9]["local_result"], "UNKNOWN")

    def test_missing_or_stale_samples_do_not_reduce_mapping_population(self):
        del self.data["evidence"]["E11"]
        self.data["evidence"]["E13"]["date"] = "2026-12-14"
        result = crosswalk(self.data)
        self.assertEqual(result["candidate_links"], 40)
        self.assertEqual(result["current_observations"], 7)
        self.assertEqual(result["matrix"][2]["receipt"], "stale")

    def test_ambiguous_identifier(self):
        catalog = load(DATA / "catalog.json")
        catalog["controls"]["CTL01"]["soc2"] = " "
        with patch("novatrust.core.load", return_value=catalog):
            with self.assertRaisesRegex(ValueError, "candidate reference"):
                crosswalk(self.data)

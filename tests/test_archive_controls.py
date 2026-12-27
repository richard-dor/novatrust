"""Exercise the draft archive catalog through the existing B1 boundary."""

import unittest
from collections import Counter

from novatrust.contracts import DATA
from novatrust.control_catalog import Invalid, read_catalog, validate_catalog


class ArchiveControls(unittest.TestCase):
    def setUp(self):
        self.data = read_catalog(DATA / "archive-controls.v1.json")

    def test_draft_coverage(self):
        summary = validate_catalog(self.data, export=True)
        self.assertEqual(summary["objective_ids"], 25)
        self.assertEqual(summary["reviewed_mappings"], 0)
        objectives = self.data["objectives"]
        self.assertEqual(len({o["statement"].casefold() for o in objectives}), 25)
        self.assertEqual(len({p["steps"][1] for p in self.data["procedures"]}), 25)
        for table in summary["records"]:
            self.assertEqual({r["lifecycle"] for r in self.data[table]}, {"draft"})
        self.assertEqual({a["state"] for a in self.data["applicability"]}, {"undetermined"})
        self.assertEqual(Counter(m["target"] for m in self.data["mappings"]),
                         Counter({r["id"] + "@1": 5 for r in self.data["requirements"]}))
        for parent, child, field in (
            ("objectives", "implementations", "objective"),
            ("mappings", "implementations", "mapping"),
            ("implementations", "procedures", "implementation"),
        ):
            expected = Counter(r["id"] + "@1" for r in self.data[parent])
            self.assertEqual(Counter(r[field] for r in self.data[child]), expected)

    def test_missing_owner(self):
        del self.data["objectives"][0]["owner"]
        with self.assertRaises(Invalid):
            validate_catalog(self.data)

    def test_unreviewed_activation(self):
        self.data["implementations"][0]["lifecycle"] = "active"
        with self.assertRaises(Invalid):
            validate_catalog(self.data)

    def test_wrong_mapping(self):
        self.data["implementations"][0]["mapping"] = self.data["implementations"][1]["mapping"]
        with self.assertRaisesRegex(Invalid, "mapping_mismatch"):
            validate_catalog(self.data)

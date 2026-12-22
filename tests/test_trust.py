import unittest

from novatrust.contracts import DATA, load
from novatrust.trust import demonstration, queue


class TrustTests(unittest.TestCase):
    def test_hand_scored_groups_and_order(self):
        expected = {
            4: "11 13 14 16 17",
            3: "01 02 03 05 07 10 15 19",
            2: "04 06 12",
            1: "08 09 18 20",
        }
        data = demonstration()
        data["evidence"] = dict(reversed(data["evidence"].items()))
        rows = queue(data)
        self.assertEqual([(r["id"], r["score"]) for r in rows],
                         [("E" + n, score) for score, ids in expected.items()
                          for n in ids.split()])
        for row in rows:
            self.assertEqual(len(row["gaps"]), 4 - row["score"])
        self.assertEqual(rows[-1]["gaps"], [
            "unreviewed", "indirect or unknown source", "modified or unknown history"])

    def test_missing_is_distinct_from_negative(self):
        data = load(DATA / "orion.json")
        for _ in range(2):
            last = queue(data)[-1]
            self.assertEqual((last["id"], last["score"], last["gaps"]),
                             ("E20", 0, ["missing"]))
            data["evidence"].pop("E20", None)

    def test_invalid_provenance(self):
        for field, value in (("source", "other"), ("date", "2026-12-16"),
                             ("asset", "SYS001"), ("control", "CTL01")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                data = demonstration()
                data["evidence"]["E20"][field] = value
                queue(data)

    def test_slot_presence_and_provenance(self):
        data = load(DATA / "orion.json")
        unknown = queue(data)[-1]
        self.assertEqual(unknown["presence"], "NO_VALUE")
        self.assertEqual(len(unknown["record_sha256"]), 64)
        del data["evidence"]["E20"]
        absent = queue(data)[-1]
        self.assertEqual(absent["presence"], "ABSENT")
        self.assertIsNone(absent["record_sha256"])
        data = demonstration()
        negative = queue(data)[-1]
        self.assertEqual(negative["presence"], "OBSERVED")
        item = data["evidence"]["E20"]
        data["evidence"]["E20"] = dict(reversed(item.items()))
        self.assertEqual(queue(data)[-1], negative)
        data["evidence"]["E20"]["value"] = True
        changed = queue(data)[-1]
        self.assertEqual(changed["score"], negative["score"])
        self.assertNotEqual(changed["record_sha256"], negative["record_sha256"])

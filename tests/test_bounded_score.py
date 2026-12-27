import unittest

from development.assurance.score import EDITION, assess, fixture


def scenario(changes, duplicate=False):
    rows = fixture()
    for row in rows:
        row["status"] = changes.get(row["requirement"], "implemented")
        if duplicate and row["requirement"] == "3.1.12":
            extra = row.copy()
    return assess(rows + ([extra] if duplicate else []), edition=EDITION, ssp="CEDAR-SSP-1")


class Calculations(unittest.TestCase):
    def test_hand_examples(self):
        self.assertEqual(len(fixture()), 110)
        changes = dict.fromkeys(["3.1.12", "3.3.2", "3.5.5"], "missing")
        result = scenario(changes, True)
        self.assertEqual(result["score"], 101)
        self.assertEqual(len({d["action_id"] for d in result["deductions"]}), 3)
        self.assertEqual(result, scenario(changes))
        partial = {"3.5.3": "remote and privileged only",
                   "3.13.11": "encryption without FIPS validation"}
        self.assertEqual(scenario({})["score"], 110)
        self.assertEqual(scenario(partial)["score"], 104)
        for key, value in partial.items():
            self.assertEqual(scenario({key: value})["score"], 107)
            self.assertEqual(scenario({key: "missing"})["score"], 105)
        self.assertIsNone(scenario({"3.12.2": "planned"})["score"])
        self.assertEqual(scenario({"3.1.12": "planned"})["score"], 105)

    def test_no_score(self):
        rows = fixture()
        for data, edition, ssp, why in [
            (rows, "rev3", "CEDAR-SSP-1", "edition"),
            (rows, EDITION, None, "SSP"),
            (rows[:-1], EDITION, "CEDAR-SSP-1", "incomplete"),
            (rows + [rows[0] | {"status": "missing"}], EDITION, "CEDAR-SSP-1", "conflicting"),
            (rows + [rows[0] | {"system": "MAPLE"}], EDITION, "CEDAR-SSP-1", "outside"),
            (rows + [rows[0] | {"evidence": ""}], EDITION, "CEDAR-SSP-1", "missing"),
        ]:
            result = assess(data, edition=edition, ssp=ssp)
            self.assertIsNone(result["score"])
            self.assertIn(why, result["blocker"])
        for state in ["temporary deficiency", "enduring exception", "unknown"]:
            self.assertIn(state, scenario({"3.5.3": state})["blocker"])
        self.assertIsNone(scenario({"3.1.1": "missing"})["score"])

    def test_malformed_input_blocks_score(self):
        for records in (None, [None], fixture() + [False]):
            with self.subTest(records=type(records)):
                result = assess(records, edition=EDITION, ssp="CEDAR-SSP-1")
                self.assertIsNone(result["score"])
                self.assertIn("malformed", result["blocker"])

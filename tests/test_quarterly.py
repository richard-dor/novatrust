import unittest

from jsonschema import ValidationError

from novatrust.contracts import DATA, load
from novatrust.quarterly import packets


class QuarterlyTests(unittest.TestCase):
    def setUp(self):
        self.sources = load(DATA / "quarterly-access.json")

    def test_complete_population(self):
        results = packets(self.sources)
        self.assertEqual([p["system"] for p in results], ["aws", "github", "idp"])
        self.assertEqual([p["flagged_accounts"] for p in results], [1, 1, 2])
        for packet in results:
            self.assertEqual((packet["declared"], packet["examined"]), (2, 2))
            self.assertTrue(packet["synthetic"])
            self.assertEqual(packet["signoff"], dict(reviewer=None, decision=None, date=None))
        observed = {(p["system"], r["account"]): r["exceptions"]
                    for p in results for r in p["rows"]}
        self.assertEqual(observed, {
            ("aws", "A01"): [], ("aws", "A02"): ["UNMATCHED_OWNER"],
            ("github", "A01"): ["UNAPPROVED_ADMIN"], ("github", "A02"): [],
            ("idp", "A01"): ["ENABLED_LEAVER"], ("idp", "A02"): ["APPROVAL_UNKNOWN"],
        })

    def test_unresolved_owner_and_excess_privilege_coexist(self):
        row = self.sources["aws"]["accounts"]["A01"]
        row.update(person="P999", approved=False)
        self.assertEqual(packets(self.sources)[0]["rows"][0]["exceptions"],
                         ["UNMATCHED_OWNER", "UNAPPROVED_ADMIN"])

    def test_missing_or_partial_population(self):
        self.sources["github"]["accounts"].pop("A02")
        with self.assertRaisesRegex(ValueError, "population"):
            packets(self.sources)
        del self.sources["github"]
        with self.assertRaises(ValidationError):
            packets(self.sources)

    def test_untrusted_input(self):
        for change in ({"person": "P005\n"}, {"enabled": 1}, {"admin": None},
                       {"approved": "yes"}, {"decision": "approved"}):
            with self.subTest(change=change), self.assertRaises(ValidationError):
                sources = load(DATA / "quarterly-access.json")
                sources["idp"]["accounts"]["A01"].update(change)
                packets(sources)
        for day in ("2026-12-14", "2026-12-16"):
            with self.assertRaises(ValidationError):
                self.sources["aws"]["as_of"] = day
                packets(self.sources)

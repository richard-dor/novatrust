import unittest

from jsonschema import ValidationError

from novatrust.contracts import DATA, load
from novatrust.joins import report


class SourceJoins(unittest.TestCase):
    def setUp(self):
        self.data = load(DATA / "source-joins.json")

    def test_independent_expected_exceptions(self):
        result = report(self.data)
        self.assertEqual(result["assets"], 4)
        self.assertEqual(result["counts"], {"PASS": 16, "FAIL": 5, "UNKNOWN": 3})
        exceptions = {(row["provider"], row["account"], check): value
                      for row in result["rows"] for check, value in row["checks"].items()
                      if value != "PASS"}
        self.assertEqual(exceptions, {
            ("aws", "A1", "separate_admins"): "FAIL",
            ("github", "A1", "separate_admins"): "FAIL",
            ("aws", "A3", "owner_resolves"): "FAIL",
            ("aws", "A3", "directory_enabled"): "UNKNOWN",
            ("aws", "A3", "employed"): "UNKNOWN",
            ("github", "A2", "directory_enabled"): "FAIL",
            ("github", "A2", "employed"): "FAIL",
            ("github", "A3", "admin_mfa"): "UNKNOWN",
        })
        for source in self.data.values():
            source["rows"].reverse()
        self.assertEqual(report(self.data), result)

    def test_unresolved_privilege_prevents_clearance(self):
        self.data["aws"]["rows"][2]["role"] = "administrator"
        results = report(self.data)["rows"]
        self.assertEqual(results[-1]["checks"]["separate_admins"], "UNKNOWN")
        self.assertEqual(results[0]["checks"]["separate_admins"], "FAIL")

    def test_duplicate_and_missing_population(self):
        for name in self.data:
            with self.subTest(name=name):
                data = load(DATA / "source-joins.json")
                rows = data[name]["rows"]
                rows[1] = rows[0]
                with self.assertRaisesRegex(ValueError, "duplicate"):
                    report(data)
                rows.pop()
                with self.assertRaisesRegex(ValueError, "count"):
                    report(data)

    def test_conflicting_login_and_invalid_inputs(self):
        self.data["github"]["rows"][2]["login"] = "A1"
        with self.assertRaisesRegex(ValueError, "binding"):
            report(self.data)
        for edit in ({"date": "2026-12-14"}, {"count": True}, {"extra": True}):
            with self.assertRaises(ValidationError):
                report(self.data | {"idp": self.data["idp"] | edit})
        with self.assertRaises(ValidationError):
            report({"github": self.data["github"]})

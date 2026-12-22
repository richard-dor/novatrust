import csv
import io
import unittest

from jsonschema import ValidationError

from development.reassessment.register import export, rows
from development.reassessment.review import fixtures, report


class RegisterTests(unittest.TestCase):
    def test_reconcile_all_rows(self):
        stream = io.StringIO()
        export(stream)
        records = list(csv.DictReader(io.StringIO(stream.getvalue())))
        self.assertEqual(len(records), 8)
        self.assertEqual(len({(r["asset"], r["rule"]) for r in records}), 8)
        self.assertEqual({r["finding"] for r in records if r["finding"]},
                         {f["id"] for review in report()["reviews"] for f in review["findings"]})
        archive = next(r for r in records if r["rule"] == "ARCHIVE")
        self.assertEqual((archive["retest"], archive["state"]), ("notchecked", "REVIEW"))

    def test_missing_asset_is_visible_and_prevents_closure(self):
        _, scope, first, last = fixtures()
        last["M16"]["records"] = last["M16"]["records"][:2]
        result = list(rows("M16", scope["M16"], first["M16"], last["M16"]))
        self.assertEqual(result[0][8], "OPEN")
        self.assertEqual([r[6] for r in result[2:]], ["missing", "missing"])

    def test_reject_formula_in_owner(self):
        _, scope, first, last = fixtures()
        scope["M16"]["assets"]["AWS01"]["owner"] = "=1+1"
        with self.assertRaises(ValidationError):
            list(rows("M16", scope["M16"], first["M16"], last["M16"]))

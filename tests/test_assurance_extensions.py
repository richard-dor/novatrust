import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from hashlib import sha256

from jsonschema import ValidationError

from development.assurance import register, ssp


class Plan(unittest.TestCase):
    def test_invalid_source_records(self):
        catalog = (ssp.DATA / "catalog.json").read_text()
        scenario = (ssp.DATA / "orion.json").read_text()
        with TemporaryDirectory() as folder, patch.object(ssp, "DATA", Path(folder)):
            for defect in ("subject", "asset", "missing", "duplicate", "blank"):
                data = json.loads(scenario)
                controls = json.loads(catalog)
                if defect == "subject":
                    data["evidence"]["E01"]["account"] = "A02"
                elif defect == "asset":
                    controls["controls"]["CTL01"]["asset"] = "SYS999"
                elif defect == "missing":
                    del data["evidence"]["E01"]
                elif defect == "blank":
                    controls["controls"]["CTL01"]["objective"] = " "
                raw = json.dumps(controls)
                if defect == "duplicate":
                    raw = '{"version": 2, ' + raw[1:]
                (ssp.DATA / "catalog.json").write_text(raw)
                (ssp.DATA / "orion.json").write_text(json.dumps(data))
                with self.subTest(defect=defect), self.assertRaises((ValidationError, ValueError)):
                    ssp.render(ssp.build())

    def test_readable_plan(self):
        self.assertEqual(sha256((ssp.HERE / "moderate.txt").read_bytes()).hexdigest(),
                         "3470e8d0fd729ac0248a724a24cd67c11b72a6c21b52fbf7fd7a402ddcc2ce6d")
        doc = json.loads(json.dumps(ssp.build()))
        lines = ssp.render(doc).splitlines()[4:]
        controls = doc["system-security-plan"]["control-implementation"]["implemented-requirements"]
        self.assertEqual(len({c["control-id"] for c in controls}), 15)
        for line, control in zip(lines, controls, strict=True):
            binding, = control["by-components"]
            self.assertEqual(line.split(" | "), [control["control-id"], binding["remarks"],
                                                binding["description"]])

    def test_invalid_plan(self):
        for field, value in [("control-id", "ac-6"), ("control-id", "xx-99"),
                             ("uuid", ssp.uid("CTL02")), ("description", " "),
                             ("component-uuid", ssp.uid("missing")), ("remarks", "CTL01 / E99")]:
            with self.subTest(field=field), self.assertRaises((ValidationError, ValueError)):
                doc = ssp.build()
                row = doc["system-security-plan"]["control-implementation"]["implemented-requirements"][0]
                target = row if field in row else row["by-components"][0]
                target[field] = value
                ssp.render(doc)
        doc = ssp.build()
        del doc["system-security-plan"]["metadata"]
        with self.assertRaises(ValidationError):
            ssp.render(doc)


class Contracts(unittest.TestCase):
    sample = register.SAMPLE.read_text()

    def test_orders(self):
        rows = register.register(self.sample)
        self.assertEqual(len(rows), 12)
        self.assertEqual([(r["supplier"], r["clause"][-4:]) for r in rows if r["decision"] == "flow"],
                         [("Cedar", "7012"), ("Cedar", "7020"), ("Cedar", "7021"),
                          ("Birch", "7020"), ("Birch", "7021")])
        self.assertEqual(register.register(self.sample.replace("public and ordinary", "public and critical"))[8]["decision"], "flow")

    def test_omission_and_invalid_terms(self):
        rows = register.register(self.sample.replace(", DFARS 252.204-7021 (NOV 2025)", ""))
        self.assertEqual([r["decision"] for r in rows[3::4]], ["review omission"] * 3)
        for old, new in [("PO-02", "PO-01"), ("Birch", "Cedar"), ("2024", "2020"),
                         ("FCI", "unsure"), ("7019", "7099")]:
            with self.assertRaises(ValueError):
                register.register(self.sample.replace(old, new))

    def test_prescription_is_independent_of_presence_and_order(self):
        text = self.sample.replace("specified CMMC", "unspecified CMMC")
        row = register.register(text)[3]
        self.assertFalse(row["expected"])
        self.assertTrue(row["downstream_trigger"])
        self.assertEqual(row["decision"], "review unexpected term")
        missing = self.sample.replace("DFARS 252.204-7019 (NOV 2023)", "none")
        offer = next(r for r in register.register(missing) if r["clause"] == "252.204-7019")
        self.assertEqual(offer["source"], "OR-26-S")
        self.assertEqual(offer["decision"], "review omission")
        self.assertFalse(offer["downstream_trigger"])

    def test_cots_only(self):
        lines = self.sample.replace("mixed", "COTS-only").splitlines()
        for index in (1, 2):
            lines[index] = lines[index].split(" includes ")[0] + " includes none."
        text = "\n".join(lines)
        with self.assertRaises(ValueError):
            register.register(text)
        rows = register.register(text.replace("services", "COTS"))
        self.assertFalse(any(r["expected"] or r["present"] for r in rows))
        self.assertEqual({r["decision"] for r in rows}, {"no flow"})

    def test_extracts_require_separate_instrument_checks(self):
        first = register.register(self.sample)[0]
        self.assertEqual(first["solicitation_check"], "review omission")
        self.assertIsNone(first["revision"])
        marked = f"DFARS 252.204-7012 ({register.VARIANT})"
        both = self.sample.replace("DFARS 252.204-7012 (MAY 2024)", marked).replace(
            "DFARS 252.204-7019", marked + ", DFARS 252.204-7019")
        self.assertEqual(register.register(both)[0]["revision"], "Rev 2")
        for change in (dict(year=2029), dict(waiver=None), dict(exception=True),
                       dict(authority_current=False)):
            row = register.register(both, **change)[0]
            self.assertIsNone(row["revision"])
            self.assertEqual(row["decision"], "review scope")

    def test_award_conditions(self):
        self.assertEqual(register.register(self.sample, assessment_months=18)[2]["preaward"],
                         "within window")
        shorter = register.register(self.sample, assessment_months=18, window=12)
        self.assertEqual(shorter[2]["preaward"], "expired")
        self.assertEqual(shorter[2]["decision"], "flow")
        self.assertEqual(shorter[3]["preaward"], "verify level and status")
        self.assertEqual(register.register(self.sample.replace("CDI", "uncertain"))[0]["decision"],
                         "review scope")


class ClassComparison(unittest.TestCase):
    def test_base_normalization(self):
        from development.assurance.comparison import normalize

        self.assertEqual(normalize("ac-2"), "AC-02")
        self.assertEqual(normalize("au-12"), "AU-12")
        for value in ("ac-2.1", "ac-02-01", "ac-0", "ac-2 "):
            with self.assertRaisesRegex(ValueError, "base control"):
                normalize(value)

    def test_changed_snapshot(self):
        from development.assurance.comparison import compare

        with self.assertRaisesRegex(ValueError, "rules changed"):
            compare(register.SAMPLE)


class SourceIntegrity(unittest.TestCase):
    def test_unselected_profile_change_requires_review(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "schema.json").write_bytes((ssp.HERE / "schema.json").read_bytes())
            profile = (ssp.HERE / "moderate.txt").read_bytes()
            (root / "moderate.txt").write_bytes(profile + b"xx-99\n")
            with patch.object(ssp, "HERE", root), self.assertRaisesRegex(ValueError, "profile"):
                ssp.validate(ssp.build())

    def test_supplemental_evidence_must_resolve(self):
        from development.enclave import reconcile
        with patch.object(reconcile, "RULES", reconcile.RULES[1:]):
            with self.assertRaisesRegex(ValueError, "supplemental"):
                ssp.build()

    def test_cui_alone_does_not_resolve_coverage(self):
        sample = register.SAMPLE.read_text().replace("involves CDI", "involves CUI")
        rows = register.register(sample)
        self.assertEqual(rows[0]["decision"], "review scope")
        self.assertEqual(rows[2]["preaward"], "review coverage")
        self.assertTrue(rows[2]["review_required"])

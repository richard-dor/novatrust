"""Only the original miniature distribution is used here."""

import json
import subprocess
import sys
import unittest
from argparse import Namespace
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scf_fixture import ROOT, sheets, workbook

from novatrust import scf
from novatrust import scf_native as native
from novatrust import scf_workbook as excel
from novatrust.control_catalog import Invalid, validate_catalog
from novatrust.scf_native import Rejected, decode, stage


class Adapter(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.args = Namespace(
            json=ROOT / "native.json",
            xlsx=self.root / "toy.xlsx",
            profile=ROOT / "signatures.json",
            manifest=self.root / "manifest.json",
            output=self.root / "run",
            synthetic=True,
            authorized_local=False,
            archive=None,
            inventory=False,
            revision=None,
        )
        self.data = decode(self.args.json.read_bytes())
        self.manifest = decode((ROOT / "manifest.json").read_bytes())
        self.write_book(workbook())

    def write_book(self, raw):
        self.args.xlsx.write_bytes(raw)
        self.manifest["xlsx"] = {"bytes": len(raw), "sha256": scf.digest(raw)}
        self.args.manifest.write_text(json.dumps(self.manifest))

    def output(self, name):
        return json.loads((self.args.output / name).read_text())

    def test_native_occurrences_and_nulls(self):
        store, counts, _, _ = stage(self.data, "release")
        self.assertEqual(counts, self.manifest["counts"])
        self.assertEqual(store["native"], self.data)
        self.assertIsNone(store["native"]["assessment_objectives"][0]["procedure"])
        for i, row in enumerate(store["occurrences"]):
            self.assertEqual(row["reference"], ["2026.4", "LAB-PUB", "00.01(a), B"])
            self.assertEqual(row["pointer"], f"/controls/0/mappings/0/ids/{i}")
            self.assertEqual(row["ordinal"], i)
            self.assertEqual(row["review"], "unreviewed")
        self.assertEqual(
            [r["reason"] for r in store["annotations"]],
            ["unlinked", "unverified_objective"],
        )
        self.assertEqual(store, stage(deepcopy(self.data), "release")[0])

    def test_no_canonical_export(self):
        store = stage(self.data, "release")[0]
        self.assertEqual(store["rights"], "restricted_local")
        self.assertEqual({a["rights"] for a in store["annotations"]}, {"unknown"})
        with self.assertRaises(Invalid):
            validate_catalog(store, export=True)

    def test_malformed_documents(self):
        for raw in (
            b"{",
            b'{"a":1,"a":2}',
            b'{"a":NaN}',
            b'{"n":1e900}',
            b"[]",
            b"\xff",
        ):
            with self.assertRaises(Rejected):
                decode(raw)

    def test_release_and_schema(self):
        for field in ("release", "schema_version"):
            data = deepcopy(self.data)
            data["metadata"][field] = "OTHER"
            with self.assertRaises(Rejected):
                stage(data, "release")

    def test_duplicate_entities(self):
        for name in native.KEYS:
            data = deepcopy(self.data)
            data[name].append(data[name][0])
            with self.assertRaisesRegex(Rejected, "duplicate_id"):
                stage(data, "release")

    def test_missing_and_wrong_types(self):
        for field in self.data:
            data = deepcopy(self.data)
            del data[field]
            with self.assertRaises(Rejected):
                stage(data, "release")
        for field, value in [
            ("risk_ids", {}),
            ("threat_ids", [None]),
            ("scf_id", 1),
            ("mappings", {}),
            ("description", None),
            ("erl_references", "LAB-LOG"),
        ]:
            data = deepcopy(self.data)
            data["controls"][0][field] = value
            with self.assertRaises(Rejected):
                stage(data, "release")

    def test_bad_relationships(self):
        for group, field, value in [
            ("controls", "scf_domain_identifier", "X"),
            ("assessment_objectives", "scf_id", "X"),
            ("evidence_request_list", "scf_control_ids", ["X"]),
            ("controls", "erl_references", ["X"]),
        ]:
            data = deepcopy(self.data)
            data[group][0][field] = value
            with self.assertRaises(Rejected):
                stage(data, "release")

    def test_unknown_source_and_bad_ids(self):
        for key, value in (
            ("focal_document_identifier", "UNKNOWN"),
            ("ids", [None]),
            ("ids", "1"),
        ):
            data = deepcopy(self.data)
            data["controls"][0]["mappings"][0][key] = value
            with self.assertRaises(Rejected):
                stage(data, "release")

    def test_limits(self):
        for key, n in [
            ("MAX_DEPTH", 2),
            ("MAX_STRING", 10),
            ("MAX_LIST", 3),
            ("MAX_NODES", 10),
            ("MAX_RECORDS", 4),
            ("MAX_FANOUT", 1),
            ("MAX_REFERENCES", 1),
        ]:
            with (
                self.subTest(key=key),
                patch.object(native, key, n),
                self.assertRaises(Rejected),
            ):
                stage(decode(self.args.json.read_bytes()), "release")
        with self.assertRaisesRegex(Rejected, "byte_limit"):
            scf.read(self.args.xlsx, 20)

    def test_hash_precedes_parsing(self):
        for field in ("json", "xlsx"):
            manifest = deepcopy(self.manifest)
            manifest[field]["sha256"] = "0" * 64
            self.args.manifest.write_text(json.dumps(manifest))
            with (
                patch.object(scf, "read_workbook") as parse,
                self.assertRaisesRegex(Rejected, "source_identity"),
            ):
                scf.run(self.args)
            parse.assert_not_called()
            self.assertFalse(self.args.output.exists())

    def test_fixture_cannot_attest_release(self):
        self.args.synthetic = False
        self.args.authorized_local = True
        with self.assertRaisesRegex(Rejected, "authorization_or_manifest"):
            scf.run(self.args)

    def test_archive_hash_and_local_gate_plumbing(self):
        # Substitute an independent fixture pin. Never read a distribution archive.
        for name in ("json", "profile"):
            target = self.root / name
            target.write_bytes(getattr(self.args, name).read_bytes())
            setattr(self.args, name, target)
        archive = self.root / "dummy"
        archive.write_bytes(b"synthetic")
        self.args.archive = archive
        self.args.synthetic = False
        self.args.authorized_local = True
        self.args.revision = "a" * 40
        manifest = {
            **self.manifest,
            "id": "NVT-003B-SMF-001",
            "files": [
                self.manifest["xlsx"],
                {"bytes": 9, "sha256": scf.digest(b"synthetic")},
            ],
            "members": [dict(self.manifest["json"], name=scf.MEMBER)],
        }
        raw = json.dumps(manifest).encode()
        self.args.manifest.write_bytes(raw)
        with patch.object(scf, "PIN", scf.digest(raw)):
            archive.write_bytes(b"incorrect")
            with self.assertRaisesRegex(Rejected, "archive_identity"):
                scf.run(self.args)
            archive.write_bytes(b"synthetic")
            self.assertEqual(scf.run(self.args)["status"], "blocked")
            self.assertFalse((self.args.output / "references.json").exists())

    def test_workbook_reconciliation(self):
        self.assertEqual(scf.run(self.args)["gate"], "synthetic")
        report = self.output("reconciliation.json")
        self.assertEqual(report["metrics"], self.manifest["workbook"])
        self.assertEqual(
            report["mapping_populations"]["LAB-PUB"], {"native": 1, "workbook": 1}
        )
        self.assertEqual(report["headers"][excel.MAIN]["row"], 4)
        self.assertEqual(
            report["discrepancies"],
            [
                {
                    "category": "title",
                    "sheet": excel.MAIN,
                    "coordinate": "C5",
                    "expected": "Check the lantern",
                    "observed": "Inspect the lantern",
                }
            ],
        )
        self.assertEqual(
            {r["type"] for r in report["annotations"] if "type" in r}, excel.ANNOTATIONS
        )
        self.assertEqual(self.output("references.json")["native"], self.data)
        for item in self.args.output.iterdir():
            self.assertEqual(item.stat().st_mode & 0o777, 0o600)

    def test_inventory_only(self):
        self.args.inventory = True
        self.assertEqual(scf.run(self.args)["status"], "inventory_only")
        self.assertIn("Spare", self.output("inventory.json")["sheets"])
        self.assertFalse((self.args.output / "references.json").exists())

    def test_header_detection(self):
        for change in ("duplicate", "absent", "wrong"):
            rows = sheets()
            if change == "duplicate":
                rows[excel.MAIN].append(rows[excel.MAIN][0])
            elif change == "absent":
                del rows["STRM Errata"]
            else:
                rows[excel.MAIN][0][0] = "unexpected"
            self.write_book(workbook(rows))
            with self.assertRaises(Rejected):
                scf.run(self.args)
            self.assertFalse(self.args.output.exists())

    def test_header_moves(self):
        rows = sheets()
        rows[excel.MAIN].insert(0, ["preface"])
        self.write_book(workbook(rows))
        self.assertEqual(scf.run(self.args)["status"], "reconciled")
        self.assertEqual(
            self.output("reconciliation.json")["headers"][excel.MAIN]["row"], 5
        )

    def test_unexpected_discrepancies_block_store(self):
        rows = sheets()
        rows[excel.MAIN][1][2] = "changed"
        rows[excel.MAIN][1][3] = ""
        rows[excel.MAIN][2][0] = "different"
        self.write_book(workbook(rows))
        self.assertEqual(scf.run(self.args)["status"], "blocked")
        self.assertTrue(
            {"description", "mapping_population", "missing_id", "extra_id"}
            <= set(self.output("run.json")["diagnostics"])
        )
        self.assertFalse((self.args.output / "references.json").exists())

    def test_count_mismatch(self):
        self.manifest["counts"]["source_linked_reference_entries"] = 1
        self.write_book(workbook())
        self.assertEqual(scf.run(self.args)["status"], "blocked")
        self.assertFalse((self.args.output / "references.json").exists())

    def test_unsafe_workbook(self):
        for name in ("../escape", "/absolute", "x\\y"):
            with self.assertRaisesRegex(Rejected, "unsafe_member"):
                excel.read_workbook(
                    workbook(change=lambda parts, k=name: parts.update({k: "bad"}))
                )
        with self.assertRaisesRegex(Rejected, "unsafe_xml"):
            excel.read_workbook(
                workbook(
                    change=lambda parts: parts.update(
                        {"xl/workbook.xml": "<!DOCTYPE x>"}
                    )
                )
            )
        for limit in ("MAX_PARTS", "MAX_CELLS", "MAX_TEXT", "MAX_EXPANDED"):
            with patch.object(excel, limit, 1), self.assertRaises(Rejected):
                excel.read_workbook(workbook())

    def test_formula_cache_and_shared_strings(self):
        def change(parts):
            sheet = "xl/worksheets/sheet1.xml"
            parts[sheet] = parts[sheet].replace(
                't="inlineStr"><is><t>LAB-A</t></is>', 't="s"><v>0</v>'
            )
            parts["xl/sharedStrings.xml"] = (
                f'<sst xmlns="{excel.NS[1:-1]}"><si><t>LAB-A</t></si></sst>'
            )
            parts[sheet] = parts[sheet].replace(
                't="inlineStr"><is><t>LAB-B</t></is>',
                't="str"><f>IGNORED()</f>' + cache,
            )

        cache = ""
        with self.assertRaisesRegex(Rejected, "missing_formula_cache"):
            excel.read_workbook(workbook(change=change))
        cache = "<v>LAB-B</v>"
        self.write_book(workbook(change=change))
        self.assertEqual(scf.run(self.args)["status"], "reconciled")

    def test_immutable_and_atomic(self):
        with (
            patch.object(scf.json.JSONEncoder, "iterencode", side_effect=OSError),
            self.assertRaises(OSError),
        ):
            scf.run(self.args)
        self.assertFalse(self.args.output.exists())
        self.assertFalse(list(self.root.glob(".pending-*")))
        scf.run(self.args)
        first = self.output("run.json")
        with self.assertRaisesRegex(Rejected, "output_exists"):
            scf.run(self.args)
        self.assertEqual(first, self.output("run.json"))

    def test_output_limit(self):
        with (
            patch.object(scf, "OUTPUT_BYTES", 64),
            self.assertRaisesRegex(Rejected, "output_limit"),
        ):
            scf.run(self.args)
        self.assertFalse(self.args.output.exists())

    def test_checkout_boundary(self):
        (self.root / ".git").write_text("worktree")
        with self.assertRaisesRegex(Rejected, "checkout_path"):
            scf.run(self.args)

    def test_fixture_manifest_identity(self):
        self.assertEqual(decode((ROOT / "manifest.json").read_bytes()), self.manifest)
        self.assertEqual(scf.digest(workbook()), self.manifest["xlsx"]["sha256"])
        self.manifest["release"] = "2026.3"
        self.write_book(workbook())
        with self.assertRaisesRegex(Rejected, "manifest_release"):
            scf.run(self.args)

    def test_untrusted_profile(self):
        profile = decode(self.args.profile.read_bytes())
        profile["mappings"] = {"UNKNOWN": "Toy rules"}
        self.args.profile = self.root / "profile.json"
        self.args.profile.write_text(json.dumps(profile))
        with self.assertRaisesRegex(Rejected, "mapping_columns"):
            scf.run(self.args)

    def test_unprotected_output(self):
        self.root.chmod(0o755)
        with self.assertRaisesRegex(Rejected, "private_parent"):
            scf.run(self.args)

    def test_cli_redaction(self):
        cmd = [sys.executable, "-m", "novatrust.scf", "--synthetic"]
        for key in ("manifest", "json", "xlsx", "profile", "output"):
            cmd.extend(["--" + key, getattr(self.args, key)])
        result = subprocess.run(cmd, capture_output=True, check=True)
        self.assertEqual(json.loads(result.stdout)["gate"], "synthetic")
        self.args.manifest.write_text('{"private-marker":')
        result = subprocess.run(cmd, capture_output=True, check=False)
        self.assertEqual(result.returncode, 2)
        self.assertFalse(result.stdout)
        self.assertNotIn(b"private-marker", result.stderr)
        self.assertNotIn(str(self.root).encode(), result.stderr)

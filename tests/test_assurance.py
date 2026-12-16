import json
import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from jsonschema import Draft202012Validator, ValidationError

from novatrust.cli import main
from novatrust.contracts import CATALOG, DATA, SCENARIO, load
from novatrust.core import AS_OF, evaluate, policy, verify
from novatrust.prowler import FINDING, normalize


class Assurance(unittest.TestCase):
    def setUp(self):
        self.data = load(DATA / "orion.json")
        self.items = self.data["evidence"]
        self.scanner = load(DATA / "prowler-synthetic.json")

    def test_contracts(self):
        for schema in (CATALOG, SCENARIO, FINDING):
            Draft202012Validator.check_schema(schema)

    def test_results(self):
        report = evaluate(self.data)
        self.assertEqual(
            [r["status"] for r in report["results"]],
            ["FAIL", "FAIL", "PASS", "FAIL"] + ["PASS"] * 5 + ["UNKNOWN"],
        )
        for r in report["results"]:
            self.assertEqual(self.items[r["evidence"]]["control"], r["control"])
            for field in ("module", "source", "subject", "timestamp", "owner"):
                self.assertTrue(r[field])
        self.assertEqual(report["storage_change"], "BLOCK")
        self.assertEqual(report["results"][1]["person"], "P005")

    def test_each_check(self):
        for i in range(10):
            with self.subTest(i=i):
                for value, status in [
                    (True, "PASS"),
                    (False, "FAIL"),
                    (None, "UNKNOWN"),
                ]:
                    self.items[f"E{i + 11}"]["value"] = (
                        not value if i == 0 and value is not None else value
                    )
                    self.assertEqual(
                        evaluate(self.data)["results"][i]["status"], status
                    )

    def test_no_historical_fallback(self):
        for i in range(11, 21):
            del self.items[f"E{i}"]
        self.assertEqual(
            {row["status"] for row in evaluate(self.data)["results"]}, {"UNKNOWN"}
        )

    def test_stale(self):
        self.items["E14"]["date"] = "2026-12-14"
        self.assertEqual(evaluate(self.data)["results"][3]["status"], "UNKNOWN")

    def test_bad_values(self):
        for bad in [1, "true", [], {}]:
            self.items["E14"]["value"] = bad
            with self.assertRaises(ValidationError):
                evaluate(self.data)

    def test_date(self):
        for bad in ["2026-02-31", "2027-01-01"]:
            self.items["E14"]["date"] = bad
            with self.assertRaises((ValidationError, ValueError)):
                evaluate(self.data)

    def test_join(self):
        self.data["people"]["P012"]["active"] = True
        self.assertEqual(evaluate(self.data)["results"][0]["status"], "PASS")

    def test_generic(self):
        before = evaluate(self.data)
        self.data["people"]["P005"]["role"] = "Replacement"
        self.assertEqual(before, evaluate(self.data))

    def test_unknown_person(self):
        self.data["access"]["A01"]["person"] = "P999"
        with self.assertRaises(ValueError):
            evaluate(self.data)

    def test_substitution(self):
        self.items["E12"]["account"] = "A01"
        with self.assertRaises(ValueError):
            evaluate(self.data)

    def test_catalog_links(self):
        catalog = load(DATA / "catalog.json")
        catalog["risks"]["R1"]["obligation"] = "O9"
        with self.assertRaises(ValueError):
            verify(self.data, catalog)

    def test_version(self):
        self.data["version"] = 1
        with self.assertRaises(ValidationError):
            evaluate(self.data)

    def test_missing_field(self):
        del self.items["E13"]["reviewed"]
        with self.assertRaises(ValidationError):
            evaluate(self.data)

    def test_quality(self):
        rows = evaluate(self.data)["ranking"]
        self.assertEqual(len(rows), 20)
        self.assertEqual(rows[-1]["id"], "E20")
        self.assertEqual(rows[-1]["score"], 0)
        self.assertEqual(rows[0]["score"], 4)
        self.items["E13"]["reviewed"] = False
        self.assertEqual(evaluate(self.data)["results"][2]["status"], "PASS")

    def test_policy(self):
        tomorrow = date(2026, 12, 16)
        self.assertEqual(policy(False, AS_OF), "BLOCK")
        self.assertEqual(policy(True, AS_OF), "ALLOW")
        self.assertEqual(policy(False, AS_OF, "P003", tomorrow), "EXCEPTION")
        self.assertEqual(policy(False, AS_OF, "P003", AS_OF), "BLOCK")
        self.assertEqual(policy(False, AS_OF, None, tomorrow), "BLOCK")
        self.assertEqual(policy(None, AS_OF, "P003", tomorrow), "BLOCK")

    def test_exception(self):
        self.data["exception"] = {"owner": "P003", "expires": "2026-12-16"}
        report = evaluate(self.data)
        self.assertEqual(report["storage_change"], "EXCEPTION")
        self.assertEqual(report["results"][3]["status"], "FAIL")
        self.data["exception"]["expires"] = "2026-12-14"
        self.assertEqual(evaluate(self.data)["storage_change"], "BLOCK")
        self.data["exception"]["owner"] = "P001"
        with self.assertRaises(ValueError):
            evaluate(self.data)

    def test_scanner(self):
        self.assertEqual(normalize(self.scanner)["status"], "FAIL")
        self.scanner[0]["status_code"] = "PASS"
        self.assertEqual(normalize(self.scanner)["status"], "PASS")

    def test_unsupported_scanner(self):
        self.scanner[0]["metadata"]["product"]["version"] = "6.0"
        with self.assertRaises(ValidationError):
            normalize(self.scanner)

    def test_invalid_scanner(self):
        for bad in [[], None, {}, [{}], self.scanner * 2]:
            with self.assertRaises(ValidationError):
                normalize(bad)
        del self.scanner[0]["status_code"]
        with self.assertRaises(ValidationError):
            normalize(self.scanner)

    def test_stable_objectives(self):
        rows = evaluate(self.data)["results"]
        self.assertEqual(
            [(r["control"], r["test"], r["evidence"]) for r in rows[2:5]],
            [
                ("CTL03", "encrypted", "E13"),
                ("CTL04", "private", "E14"),
                ("CTL05", "logging", "E15"),
            ],
        )
        self.assertEqual(normalize(self.scanner)["control"], "CTL04")

    def test_asset_substitution(self):
        for key in ("E03", "E13"):
            original = self.items[key].copy()
            for field, wrong in (
                ("asset", "SYS003"),
                ("source", "cloud-config.SYS003"),
                ("asset", "SYS999"),
            ):
                with self.subTest(key=key, field=field, wrong=wrong):
                    self.items[key] = {**original, field: wrong}
                    with self.assertRaises(ValueError):
                        evaluate(self.data)
            self.items[key] = original

    def test_missing_asset(self):
        del self.items["E13"]["asset"]
        with self.assertRaises(ValidationError):
            evaluate(self.data)

    def test_source_and_history(self):
        def score():
            report = evaluate(self.data)
            self.assertEqual(report["results"][2]["status"], "PASS")
            return next(r["score"] for r in report["ranking"] if r["id"] == "E13")

        item = self.items["E13"]
        item["reviewed"] = True
        self.assertEqual(score(), 4)
        item["reliability"] = "attested"
        self.assertEqual(score(), 3)
        item["modifications"] = 1
        self.assertEqual(score(), 2)
        item.update(reliability="unknown", modifications=None)
        self.assertEqual(score(), 2)
        item["modifications"] = -1
        with self.assertRaises(ValidationError):
            evaluate(self.data)

    def test_four_frameworks(self):
        catalog = load(DATA / "catalog.json")
        for c in catalog["controls"].values():
            for field in ("iso27001", "nist80053", "soc2", "pci"):
                self.assertTrue(c[field])
        for field in ("iso27001", "nist80053"):
            c = catalog["controls"]["CTL03"]
            value = c.pop(field)
            with self.assertRaises(ValidationError):
                verify(self.data, catalog)
            c[field] = value

    def test_independent_proposal(self):
        self.data["proposal"]["private"] = True
        report = evaluate(self.data)
        self.assertEqual(report["storage_change"], "ALLOW")
        self.assertEqual(report["results"][3]["status"], "FAIL")
        self.items["E14"]["value"] = True
        self.data["proposal"]["private"] = False
        report = evaluate(self.data)
        self.assertEqual(report["storage_change"], "BLOCK")
        self.assertEqual(report["results"][3]["status"], "PASS")
        self.data["exception"] = {"owner": "P003", "expires": "2026-12-16"}
        self.assertEqual(evaluate(self.data)["storage_change"], "EXCEPTION")
        self.data["proposal"]["private"] = None
        self.assertEqual(evaluate(self.data)["storage_change"], "BLOCK")
        self.data["proposal"]["asset"] = "SYS003"
        with self.assertRaises(ValidationError):
            evaluate(self.data)

    def test_partial_output_is_never_published(self):
        with (
            TemporaryDirectory() as folder,
            patch.object(sys, "argv", ["novatrust", "--output", folder]),
            patch("novatrust.cli.markdown", side_effect=OSError),
            patch("sys.stderr"),
        ):
            with self.assertRaises(SystemExit) as exit_error:
                main()
            self.assertEqual(exit_error.exception.code, 2)
            self.assertEqual(list(Path(folder).iterdir()), [])

    def test_invalid_rerun(self):
        with TemporaryDirectory() as folder:
            cmd = [sys.executable, "-m", "novatrust.cli", "--output", folder]
            subprocess.run(cmd, check=True, capture_output=True)
            root = Path(folder)
            (previous,) = root.glob("run-*/results.json")
            original = previous.read_bytes()
            for option in ("--scenario", "--prowler"):
                result = subprocess.run(
                    cmd + [option, previous], check=False, capture_output=True
                )
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertEqual(list(root.iterdir()), [previous.parent])
                self.assertEqual(previous.read_bytes(), original)

    def test_cli(self):
        with TemporaryDirectory() as folder:
            cmd = [sys.executable, "-m", "novatrust.cli", "--output", folder]

            def run(*args):
                result = subprocess.run(
                    cmd + list(args), check=True, capture_output=True, text=True
                )
                return (
                    Path(result.stdout.splitlines()[0].removeprefix("Reports: "))
                    / "results.json"
                )

            path = run()
            first = path.read_bytes()
            second = run()
            self.assertNotEqual(path, second)
            self.assertEqual(first, second.read_bytes())
            markdown = path.with_suffix(".md").read_text()
            self.assertIn("E20 | missing | UNKNOWN", markdown)
            self.assertIn("returned FAIL (CTL04)", markdown)
            self.assertIn("A.8.24 | SC-28", markdown)
            after = load(run("--remediate"))["results"]
            self.assertEqual(after[0]["status"], "PASS")
            self.assertEqual(after[1:], json.loads(first)["results"][1:])

    def test_cli_invalid(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "invalid.json"
            for raw in [None, "{", '{"version":1,"version":1}']:
                if raw:
                    path.write_text(raw)
                result = subprocess.run(
                    [
                        sys.executable,
                        "-m",
                        "novatrust.cli",
                        "--output",
                        folder,
                        "--scenario",
                        path,
                    ],
                    check=False,
                    capture_output=True,
                )
                self.assertEqual(result.returncode, 2)
                self.assertFalse((path.parent / "results.json").exists())

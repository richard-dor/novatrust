"""Evidence lineage must survive a simulated retest."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from novatrust.cli import main
from novatrust.contracts import DATA, load


class Trace(unittest.TestCase):
    def report(self, scenario, *options):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "sample.json"
            source.write_text(json.dumps(scenario))
            args = ["novatrust", "--scenario", str(source), "--output", folder, *options]
            with patch("sys.argv", args), patch("sys.stdout"):
                main()
            self.assertEqual(scenario, load(source))
            return load(next(Path(folder).glob("run-*/results.json")))

    def test_original_and_retest(self):
        data = load(DATA / "orion.json")
        before = self.report(data)
        after = self.report(data, "--remediate")
        trace = after["lineage"]
        self.assertEqual(trace["original"], before["results"])
        self.assertEqual(trace["input_sha256"], before["lineage"]["input_sha256"])
        self.assertNotEqual(trace["input_sha256"], trace["evaluated_sha256"])
        self.assertEqual(trace["change"], {"evidence": "E11", "from": True, "to": False})
        self.assertTrue(trace["original"][0]["observed"])
        self.assertFalse(after["results"][0]["observed"])
        self.assertEqual(trace["slots"]["E11"]["date"], data["evidence"]["E11"]["date"])
        self.assertEqual(len(trace["slots"]), 10)

    def test_absent_stale_and_changed_input(self):
        data = load(DATA / "orion.json")
        del data["evidence"]["E11"]
        first = self.report(data)["lineage"]
        self.assertIsNone(first["slots"]["E11"])
        self.assertIsNone(first["change"])
        self.assertEqual(first["input_sha256"], first["evaluated_sha256"])
        data["evidence"]["E12"]["date"] = "2026-12-14"
        second = self.report(data)
        self.assertNotEqual(first["input_sha256"], second["lineage"]["input_sha256"])
        self.assertEqual(second["lineage"]["slots"]["E12"]["date"], "2026-12-14")
        self.assertEqual(second["results"][1]["status"], "UNKNOWN")

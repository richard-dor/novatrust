import unittest
from datetime import date

from jsonschema import ValidationError

from development.reassessment.review import ROOT, compare, fixtures, report
from development.reassessment.xccdf import exercise, parse


class ProjectionTests(unittest.TestCase):
    def setUp(self):
        _, inventory, first, _ = fixtures()
        self.scope = inventory["M21"]
        self.first = first["M21"]
        self.raw = (ROOT / "retest.xml").read_bytes()

    def test_replay_matches_shared_workpaper(self):
        self.assertEqual(exercise(), exercise())
        self.assertEqual(exercise()["review"], report()["reviews"][1])
        self.assertEqual(len(exercise()["sha256"]), 2)

    def test_omission_blocks_closure(self):
        raw = b"\n".join(line for line in self.raw.splitlines() if b"_CLOCK" not in line)
        retest = parse(raw, self.scope)
        result = compare("M21", self.scope, self.first, retest, date(2026, 12, 15))
        self.assertFalse(result["complete"])
        self.assertEqual(result["retest"]["missing"], 1)
        self.assertEqual(result["findings"][0]["state"], "OPEN")

    def test_reject_ambiguous_or_unrelated_results(self):
        for old, new in [(b"LAB01", b"OTHER"), (b"linux-exercise", b"other"),
                         (b"v1", b"v2"), (b"_CLOCK", b"_AUDIT"), (b"1.2", b"1.1"),
                         (b"notchecked", b"fixed"), (b"00:00:00Z", b"12:00:00Z"),
                         (b"<result>", b"<result extra='1'>"),
                         (b"</result>", b"</result><result>pass</result>"),
                         (b"</target>", b"</target><target>LAB01</target>")]:
            with self.subTest(old=old), self.assertRaises((ValueError, ValidationError)):
                parse(self.raw.replace(old, new), self.scope)

    def test_boundaries(self):
        for raw in (b"", self.raw[:-3], b" " * 32769, b"<!DOCTYPE test>" + self.raw,
                    b"<?xml version='1.0'?>" + self.raw, self.raw.replace(b"pass", b"p&#97;ss"),
                    self.raw.decode().encode("utf-16le")):
            with self.assertRaises(ValueError):
                parse(raw, self.scope)

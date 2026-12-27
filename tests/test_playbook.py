import re
import unittest
from pathlib import Path


class PlaybookTests(unittest.TestCase):
    def test_positions_and_redline_references(self):
        path = Path(__file__).resolve().parents[1] / "docs/capabilities/M08.md"
        guide, exercise = path.read_text().split("## Redline exercise")
        rows = [line.split(" | ") for line in guide.splitlines() if re.match(r"S\d+ \|", line)]
        keys = [row[0] for row in rows]
        self.assertEqual(keys, [f"S{i:02}" for i in range(1, 16)])
        self.assertEqual(len({row[1] for row in rows}), 15)
        for row in rows:
            self.assertEqual(len(row), 6)
            self.assertTrue(all(field.strip() for field in row))
            self.assertEqual(len(set(row[2:5])), 3)
        cited = set(re.findall(r"\bS\d+\b", exercise))
        self.assertTrue(cited <= set(keys))
        self.assertEqual(cited, {"S06", "S07", "S08", "S09"})
        self.assertEqual(len(re.findall(r"~~.+?~~ \*\*.+?\*\*", exercise, re.S)), 2)

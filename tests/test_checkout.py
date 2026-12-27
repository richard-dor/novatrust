import unittest
from pathlib import Path

from novatrust.contracts import DATA, load


class CheckoutTests(unittest.TestCase):
    def test_candidate_references_and_projected_reuse(self):
        page = Path(__file__).resolve().parents[1] / "docs/capabilities/M07.md"
        text = page.read_text()
        controls = load(DATA / "catalog.json")["controls"]
        rows = [line.split(" | ") for line in text.splitlines() if line.startswith("CTL")]
        self.assertEqual(len(rows), 6)
        self.assertEqual(len({row[0] for row in rows}), 6)
        shared = set()
        for key, pci, soc, plan, reason in rows:
            self.assertEqual((pci, soc), (controls[key]["pci"], controls[key]["soc2"]))
            self.assertTrue(reason.strip())
            self.assertIn(plan, ("Shared", "Separate"))
            if plan == "Shared":
                shared.add(key)
        self.assertEqual(shared, {"CTL01", "CTL02", "CTL08"})
        asks = 2 * len(rows)
        self.assertEqual(asks - len(shared), 9)
        self.assertIn(f"reduction of {len(shared) / asks:.0%}", text)

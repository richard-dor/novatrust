import unittest
from datetime import date

from jsonschema import ValidationError

from novatrust.contracts import DATA, load
from novatrust.monitoring import assess, digest, exercise, history

END = date(2026, 12, 15)


class MonitoringTests(unittest.TestCase):
    def setUp(self):
        self.facts = load(DATA / "monitoring.json")
        self.scanner = load(DATA / "prowler-synthetic.json")

    def test_hand_checked_results_and_gaps(self):
        run = exercise()
        checks = run["snapshot"]["report"]["checks"]
        self.assertEqual(len(checks), 10)
        self.assertEqual({r["rule"] for r in checks if r["result"] == "FAIL"},
                         {"CTL04", "log_retention_days", "delete_protection"})
        self.assertEqual([r["rule"] for r in checks if r["result"] == "UNKNOWN"],
                         ["last_restore_age_days"])
        self.assertEqual(len(run["synthetic_days"]), 14)
        self.assertEqual(list(run["synthetic_days"].values()).count(None), 13)
        self.assertEqual(run["synthetic_days"][END.isoformat()], run["snapshot"]["sha256"])
        self.assertEqual(run["hypothetical_tls_sequence"], ["PASS", "FAIL", "PASS"])
        self.assertEqual(run["live_days"], 0)

    def test_boundaries(self):
        facts = self.facts | dict(last_restore_age_days=90, log_retention_days=90,
                                  policy_review_age_days=31)
        checks = assess(facts, self.scanner)["report"]["checks"]
        results = {r["rule"]: r["result"] for r in checks}
        self.assertEqual(results["policy_review_age_days"], "FAIL")
        self.assertEqual(results["last_restore_age_days"], "PASS")
        self.assertEqual(results["log_retention_days"], "PASS")

    def test_bad_input(self):
        for edit in ({"timestamp": 0}, {"asset": "other"}, {"tls_required": "false"},
                     {"log_retention_days": -1}, {"extra": True}):
            with self.subTest(edit=edit), self.assertRaises((ValidationError, ValueError)):
                assess(self.facts | edit, self.scanner)

    def test_history_integrity(self):
        item = assess(self.facts, self.scanner)
        with self.assertRaises(ValueError):
            history(END, [item, item])
        with self.assertRaises(ValueError):
            history(date(2026, 12, 14), [item])
        item["report"]["checks"][0]["result"] = "PASS"
        with self.assertRaisesRegex(ValueError, "untrusted"):
            history(END, [item])
        item["report"]["checks"][0] = item["report"]["checks"][1]
        item["sha256"] = digest(item["report"])
        with self.assertRaisesRegex(ValueError, "coverage"):
            history(END, [item])

    def test_rehashed_changes_cannot_supply_history(self):
        for field in ("checks", "observed", "facts_sha256", "scanner_sha256"):
            item = assess(self.facts, self.scanner)
            body = item["report"]
            if field == "checks":
                body[field][0]["result"] = "PASS"
            elif field == "observed":
                body[field] = "2026-12-14T12:00:00+00:00"
            else:
                body[field] = "0" * 64
            item["sha256"] = digest(body)
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "source"):
                history(END, [item])

    def test_independent_source_selection(self):
        alternate = self.facts | {"tls_required": False}
        item = assess(alternate, self.scanner)
        sources = [(alternate, self.scanner)]
        with self.assertRaisesRegex(ValueError, "source"):
            history(END, [item])
        with self.assertRaisesRegex(ValueError, "source"):
            history(END, [item], sources=[])
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            history(END, [item], sources=sources + [(self.facts, self.scanner)])
        self.assertEqual(history(END, [item], sources=sources)[END.isoformat()], item["sha256"])
        self.assertTrue(all(v is None for v in history(END, [], sources=sources).values()))

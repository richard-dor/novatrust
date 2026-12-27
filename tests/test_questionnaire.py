import unittest

from jsonschema import ValidationError

from development.questionnaire.draft import ROOT, retrieve, run
from development.questionnaire.grade import batch_id, score
from novatrust.contracts import load


class QuestionnaireTests(unittest.TestCase):
    def test_expected_topics_and_abstentions(self):
        topics = ("ACCESS EXIT MFA BACKUP RESTORE NETWORK STORAGE LOGS ALERT VENDORS "
                  "CHANGE INCIDENT TRAINING DELETION SUPPORT KEYS ISOLATION PATCH EXPORT LOCATION")
        expected = ["knowledge.json#" + t for t in topics.split() for _ in range(2)]
        output = run()
        self.assertEqual([r["citation"] for r in output["rows"]], expected + [None] * 10)
        self.assertEqual(output["valid_citations"], 40)
        self.assertEqual(output["abstained"], 10)
        self.assertIsNone(output["human_accuracy"])
        self.assertEqual(output["pending_review"], 50)

    def test_no_guessing(self):
        kb = load(ROOT / "knowledge.json")
        for question, source, reason in [
            ("Do backups require MFA?", kb, "ambiguous"),
            ("What is your insurer?", kb, "no_topic"),
            ("Is MFA required?", {}, "missing_source"),
        ]:
            self.assertEqual(retrieve(question, source),
                             dict(status="ABSTAIN", citation=None, excerpt=None, reason=reason))
        with self.assertRaises(ValueError):
            retrieve(" " * 501, kb)

    def test_scoring_arithmetic_only(self):
        rows = run()["rows"]
        labels = [dict(id=i, grade="correct" if i <= 35 else "incomplete") for i in range(1, 51)]
        review = dict(batch=batch_id(rows), labels=labels)
        self.assertEqual(score(rows, review)["accuracy"], 0.7)
        with self.assertRaises(ValidationError):
            score(rows, review | {"batch": "old"})
        with self.assertRaises(ValidationError):
            score(rows, review | {"labels": labels[:-1]})
        labels[0]["id"] = 2
        with self.assertRaises(ValueError):
            score(rows, review)

    def test_rehashed_substitutions_are_not_current_drafts(self):
        original = run()["rows"]
        labels = [dict(id=i, grade="correct") for i in range(1, 51)]
        for index, edit in [
            (0, {"citation": "knowledge.json#EXIT", "excerpt": original[2]["excerpt"]}),
            (0, {"excerpt": "Unverified statement"}),
            (0, {"question": "A different question?"}),
            (0, {"id": True}),
            (40, {"citation": original[0]["citation"]}),
        ]:
            with self.subTest(index=index, edit=edit):
                rows = original.copy()
                rows[index] = rows[index] | edit
                with self.assertRaisesRegex(ValueError, "current questionnaire"):
                    score(rows, dict(batch=batch_id(rows), labels=labels))

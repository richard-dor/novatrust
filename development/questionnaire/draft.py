"""Retrieve fictional excerpts for review, with no external calls or approvals."""

import json
import re
from pathlib import Path

from novatrust.contracts import load

ROOT = Path(__file__).parent
PHRASES = {
    "ACCESS": ("administrator access", "administrator permissions"),
    "EXIT": ("departing staff", "departure list"),
    "MFA": ("second factor", "mfa"),
    "BACKUP": ("backups", "backup copies"),
    "RESTORE": ("recovery target", "restoration"),
    "NETWORK": ("tls", "encrypted in transit"),
    "STORAGE": ("at rest", "on disk"),
    "LOGS": ("administrative logs", "audit log retention"),
    "ALERT": ("log delivery",),
    "VENDORS": ("supplier assurance", "vendor assurance"),
    "CHANGE": ("production changes", "change approval"),
    "INCIDENT": ("tabletop", "incident exercises"),
    "TRAINING": ("security awareness training", "security training"),
    "DELETION": ("delete active customer records", "customer deletion"),
    "SUPPORT": ("support access", "support session"),
    "KEYS": ("rotate encryption keys", "key rotation"),
    "ISOLATION": ("tenant boundary", "tenant isolation"),
    "PATCH": ("critical patch", "critical updates"),
    "EXPORT": ("evidence exports", "exported evidence"),
    "LOCATION": ("primary database", "main database"),
}


def retrieve(question, knowledge):
    if not isinstance(question, str) or not question.strip() or len(question) > 500:
        raise ValueError("invalid question")
    hits = [key for key, phrases in PHRASES.items()
            if any(re.search(r"\b" + phrase + r"\b", question.casefold()) for phrase in phrases)]
    reason = "ambiguous" if hits else "no_topic"
    if len(hits) == 1:
        key = hits[0]
        excerpt = knowledge.get(key)
        if isinstance(excerpt, str) and excerpt.strip():
            return dict(status="DRAFT", excerpt=excerpt, citation="knowledge.json#" + key,
                        reason="topic_match")
        reason = "missing_source"
    return dict(status="ABSTAIN", excerpt=None, citation=None, reason=reason)


def run():
    knowledge = load(ROOT / "knowledge.json")
    questions = (ROOT / "questions.txt").read_text(encoding="utf-8").splitlines()
    if len(questions) != 50 or len(set(questions)) != 50:
        raise ValueError("question population mismatch")
    rows = [dict(id=i, question=q, **retrieve(q, knowledge)) for i, q in enumerate(questions, 1)]
    drafts = [r for r in rows if r["status"] == "DRAFT"]
    valid = sum(knowledge.get(r["citation"].split("#")[1]) == r["excerpt"] for r in drafts)
    return {"synthetic": True, "questions": len(rows), "drafts": len(drafts),
            "abstained": len(rows) - len(drafts), "valid_citations": valid,
            "citation_rate": valid / len(drafts) if drafts else None,
            "human_accuracy": None, "pending_review": len(rows), "rows": rows}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

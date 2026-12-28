"""Offline SYS008 assessment. A recommendation never authorizes use."""
import csv
from pathlib import Path

ROOT = Path(__file__).parent


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def score(questions, answers):
    expected = {f"Q{i:02}" for i in range(1, 21)}
    for rows in questions, answers:
        if len(rows) != 20 or {r["question_id"] for r in rows} != expected:
            raise ValueError("question set")
    if {r["question_id"]: r for r in questions} != {r["question_id"]: r for r in read("questions.csv")}:
        raise ValueError("use the versioned question set")
    ratings = {r["question_id"]: r["rating"] for r in answers}
    if set(ratings.values()) - {"YES", "NO", "UNKNOWN", "CONFLICT", "UNSUPPORTED"}:
        raise ValueError("rating")
    total = covered = 0
    veto = conditional = False
    for q in questions:
        if q["weight"] != "5" or q["criticality"] not in {"critical", "standard"}:
            raise ValueError("rubric fields")
        value = ratings[q["question_id"]]
        critical = q["criticality"] == "critical"
        total += 5 * (value == "YES")
        covered += 5 * (value in ("YES", "NO"))
        veto |= value in ("CONFLICT", "UNSUPPORTED") or (critical and value == "NO")
        conditional |= critical and value == "UNKNOWN"
    decision = "reject" if veto or total < 70 else (
        "approve with conditions" if conditional or total < 90 else "approve")
    return total, covered, decision

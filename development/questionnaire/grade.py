"""Score a complete set of reviewer labels bound to the exact draft batch."""

import hashlib
import json
from collections import Counter

from novatrust.contracts import record, validate
from novatrust.control_schema import choice

from .draft import run


def batch_id(rows):
    return hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()


def score(rows, review):
    current = batch_id(run()["rows"])
    if batch_id(rows) != current:
        raise ValueError("rows do not match the current questionnaire")
    label = record(id={"type": "integer", "minimum": 1, "maximum": 50},
                   grade=choice("correct unsupported incomplete wrong_source missed_answer"))
    validate(record(batch={"const": current},
                    labels={"type": "array", "items": label, "minItems": 50, "maxItems": 50}),
             review)
    expected = set(range(1, 51))
    if (len(rows) != 50 or {row["id"] for row in rows} != expected
            or {label["id"] for label in review["labels"]} != expected):
        raise ValueError("incomplete review")
    counts = Counter(label["grade"] for label in review["labels"])
    return {"accuracy": counts["correct"] / 50, "categories": dict(counts)}

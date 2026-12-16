"""Closed Draft 2020-12 contracts for the version 2 scenario."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator

DATA = Path(__file__).with_name("data")
TEXT = {"type": "string", "pattern": "^[A-Za-z0-9 .@-]+$"}
BOOL = {"type": "boolean"}
DAY = {"type": "string", "format": "date"}


def record(**fields):
    return {
        "type": "object",
        "properties": fields,
        "required": list(fields),
        "additionalProperties": False,
    }


def index(pattern, item, minimum=1):
    return {
        "type": "object",
        "propertyNames": {"pattern": "^(?:" + pattern + ")$"},
        "minProperties": minimum,
        "additionalProperties": item,
    }


CONTROL = record(
    objective=TEXT,
    asset=TEXT,
    risk=TEXT,
    soc2=TEXT,
    pci=TEXT,
    iso27001={"type": "string", "pattern": r"^A\.[5-8]\.[0-9]+$"},
    nist80053={"type": "string", "pattern": "^[A-Z]{2}-[0-9]+$"},
    test=TEXT,
)
CATALOG = record(
    version={"const": 2},
    controls=index("CTL[0-9]{2}", CONTROL, 10),
    risks=index("R[1-5]", record(title=TEXT, obligation=TEXT), 5),
    clauses=index("O[1-3]", record(customer=TEXT, text=TEXT, position=TEXT), 3),
)
OBSERVATION = {
    "control": TEXT,
    "date": DAY,
    "value": {"type": ["boolean", "null"]},
    "reviewed": BOOL,
    "asset": TEXT,
    "reliability": {"enum": ["direct", "attested", "unknown"]},
    "modifications": {"type": ["integer", "null"], "minimum": 0},
}
SCENARIO = record(
    version={"const": 2},
    synthetic={"const": True},
    enterprise=TEXT,
    proposal=record(asset={"const": "SYS004"}, private={"type": ["boolean", "null"]}),
    workforce={"type": "integer", "minimum": 1},
    people=index(
        "P[0-9]{3}",
        record(
            role=TEXT,
            manager={"anyOf": [TEXT, {"type": "null"}]},
            active=BOOL,
            email={"type": "string", "pattern": r"^[a-z0-9]+@[a-z0-9]+\.example$"},
        ),
    ),
    systems=index("SYS00[1-5]", record(name=TEXT, owner=TEXT), 5),
    external=index("C00[1-3]|[XT]001", TEXT, 5),
    access=index("A[0-9]{2}", record(person=TEXT, privileged=BOOL)),
    evidence=index(
        "E[0-9]{2}",
        {
            "oneOf": [
                record(**OBSERVATION, source=TEXT, account=TEXT),
                record(**OBSERVATION, source=TEXT),
            ]
        },
        0,
    ),
)


SCENARIO["properties"]["exception"] = record(owner=TEXT, expires=DAY)

RESULT = record(
    module={"enum": ["M03", "M09"]},
    control=TEXT,
    test=TEXT,
    subject=TEXT,
    person={"anyOf": [TEXT, {"type": "null"}]},
    owner=TEXT,
    source=TEXT,
    timestamp={"type": "string", "format": "date-time"},
    evidence=TEXT,
    status={"enum": ["PASS", "FAIL", "UNKNOWN"]},
    receipt=TEXT,
    observed={"type": ["boolean", "null"]},
)


def validate(schema, value):
    Draft202012Validator(
        schema, format_checker=Draft202012Validator.FORMAT_CHECKER
    ).validate(value)


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def invalid_constant(value):
    raise ValueError("invalid JSON constant")


def load(path):
    return json.loads(
        path.read_text(encoding="utf-8"),
        object_pairs_hook=unique,
        parse_constant=invalid_constant,
    )


def reference(key, table):
    if key not in table:
        raise ValueError("unresolved reference")
    return table[key]

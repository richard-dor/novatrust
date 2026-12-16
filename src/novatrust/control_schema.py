"""Closed, revision-qualified B1 control records, JSON Schema 2020-12."""

from .contracts import DAY, record

TEXT = {"type": "string", "pattern": r"\S", "maxLength": 4096}
ID = {"type": "string", "pattern": r"^[A-Z][A-Z0-9_-]{0,63}(?![\s\S])"}
REF = {"type": "string", "pattern": r"^[A-Z][A-Z0-9_-]{0,63}@[1-9][0-9]{0,8}(?![\s\S])"}
STAMP = {"type": "string", "pattern": r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ(?![\s\S])"}
NULL = {"type": "null"}


def choice(values):
    return {"enum": values.split()}


def optional(schema):
    return {"anyOf": [schema, NULL]}


def many(schema, minimum=1):
    return {
        "type": "array",
        "items": schema,
        "minItems": minimum,
        "maxItems": 128,
        "uniqueItems": True,
    }


def entity(**fields):
    return record(
        id=ID,
        revision={"type": "integer", "minimum": 1, "maximum": 999999999},
        lifecycle=choice("draft active retired"),
        origin=choice("original external"),
        rights=choice("original_public restricted_local unknown"),
        provenance=TEXT,
        **fields,
    )


MODE = choice("manual automated hybrid")
RECORDS = {
    "sources": entity(
        publisher=TEXT,
        title=TEXT,
        edition=TEXT,
        url={
            "type": "string",
            "pattern": r"^https://[^\s/?#]+(?:/\S*)?$",
            "maxLength": 2048,
        },
        kind=choice("fictional policy standard law contract"),
        retrieved=DAY,
        acquired={"type": "boolean"},
        sha256=optional({"type": "string", "pattern": r"^[0-9a-f]{64}(?![\s\S])"}),
    ),
    "requirements": entity(
        source=REF, native=TEXT, locator=TEXT, scope=many(ID), local_text=optional(TEXT)
    ),
    "applicability": entity(
        requirement=REF,
        scope=ID,
        basis=choice("legal contract adopted internal"),
        state=choice(
            "applicable adopted contractual conditional not_applicable undetermined"
        ),
        rationale=TEXT,
        facts=many(TEXT),
        reviewer=ID,
        effective=DAY,
        review_trigger=TEXT,
    ),
    "objectives": entity(
        statement=optional(TEXT),
        external_reference=optional(REF),
        authorization=optional(TEXT),
        domain=TEXT,
        owner=ID,
        rationale=TEXT,
        scope=many(ID),
        mode=MODE,
    ),
    "mappings": entity(
        focal=REF,
        target=REF,
        direction={"const": "focal_to_target"},
        relation=choice(
            "equal subset superset intersects no_relationship supports unspecified"
        ),
        rationale=TEXT,
        limitations=TEXT,
        upstream_value=optional(TEXT),
        review=choice("candidate reviewed"),
        reviewer=optional(ID),
        reviewed_at=optional(STAMP),
    ),
    "implementations": entity(
        objective=REF,
        scope=ID,
        owner=ID,
        applicability=REF,
        mapping=REF,
        parameters=many(record(name=TEXT, value=TEXT), 0),
        dependencies=many(REF, 0),
        inherits=optional(REF),
        effective=DAY,
        expires=optional(DAY),
    ),
    "procedures": entity(
        implementation=REF,
        subject=ID,
        evidence_contract=TEXT,
        freshness_hours={"type": "integer", "minimum": 1},
        mode=MODE,
        code=optional(ID),
        steps=many(TEXT, 0),
    ),
}

CATALOG = record(
    version={"const": "1.0"},
    blueprint={"const": "1.2"},
    synthetic={"const": True},
    **{
        name: {"type": "array", "items": {"$ref": "#/$defs/" + name}, "maxItems": 1000}
        for name in RECORDS
    },
)
CATALOG.update(
    {
        "$defs": RECORDS,
        "$id": "urn:novatrust:control-contracts:1.0",
        "$schema": "https://json-schema.org/draft/2020-12/schema",
    }
)

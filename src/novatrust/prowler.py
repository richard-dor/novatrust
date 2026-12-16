"""M09 projection of one synthetic Prowler 5.5.0 finding."""

from .contracts import TEXT, validate


def fields(**properties):
    return {"type": "object", "required": list(properties), "properties": properties}


FINDING = fields(
    metadata=fields(
        product=fields(
            uid={"const": "prowler"},
            name={"const": "Prowler"},
            vendor_name={"const": "Prowler"},
            version={"const": "5.5.0"},
        ),
        event_code={"const": "s3_bucket_public_access"},
        version={"const": "1.4.0"},
    ),
    class_uid={"const": 2004},
    type_uid={"const": 200401},
    activity_id={"const": 1},
    severity_id={"enum": [0, 1, 2, 3, 4, 5, 6, 99]},
    status={"const": "New"},
    status_id={"const": 1},
    status_code={"enum": ["PASS", "FAIL"]},
    time={"const": 1797292800},
    finding_info=fields(
        uid={"type": "string", "pattern": "^[a-zA-Z0-9:_./-]+$"}, title=TEXT
    ),
    resources={
        "type": "array",
        "minItems": 1,
        "maxItems": 1,
        "items": fields(uid={"const": "arn:aws:s3:::orion-example"}),
    },
)


def normalize(records):
    validate({"type": "array", "minItems": 1, "maxItems": 1, "items": FINDING}, records)
    item = records[0]
    return {
        "module": "M09",
        "control": "CTL04",
        "source": "prowler-5.5.0",
        "timestamp": item["time"],
        "subject": item["resources"][0]["uid"],
        "evidence": item["finding_info"]["uid"],
        "status": item["status_code"],
    }

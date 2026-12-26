"""Compare the historical SSP to a separately downloaded rules snapshot."""

import json
from hashlib import sha256
from pathlib import Path
import re

from novatrust.contracts import DATA, load
from . import ssp

DIGEST = "f3f4efc9a25ce2610e6a5469c43b7ee77afb8029601272f01a688b89f83e8de4"


def normalize(control):
    match = re.fullmatch(r"([a-z]{2})-([1-9][0-9]?)", control)
    if not match:
        raise ValueError("expected a base control")
    return f"{match[1].upper()}-{int(match[2]):02}"


def compare(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError("rules changed, review required")
    rules = json.loads(raw)["CTL"]
    document = ssp.build()
    ssp.validate(document)
    evidence = load(DATA / "orion.json")["evidence"]
    result = []
    for control, key, slot, statement in ssp.rows():
        base = normalize(control)
        family = rules[base[:2]]
        variants = {}
        for name, item in family.items():
            if name == base or name.startswith(base + "-"):
                variants[name] = dict(force=item.get("varies_by_class", {}).get("c", {}).get("force"),
                                      parameters=[p["parameterId"] for p in item.get("parameters", [])])
        if base not in variants or not variants[base]["force"]:
            raise ValueError("unresolved base control")
        sample = None
        if key.startswith("CTL"):
            sample = f"E{int(slot[1:]) + 10}"
            if evidence.get(sample, {}).get("control") != key:
                raise ValueError("unresolved assessment slot")
        result.append(dict(base=base, rules=variants, historical_statement=statement,
                           reference=slot, assessment_slot=sample, applicability="unreviewed",
                           parameter_fit="unreviewed", implementation_fit="unreviewed"))
    return result


if __name__ == "__main__":
    import sys
    print(json.dumps(compare(Path(sys.argv[1])), indent=2))

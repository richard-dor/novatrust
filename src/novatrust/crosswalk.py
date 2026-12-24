"""M11 candidate inventory. A repeated reference cannot authorize reuse."""

import json
from collections import defaultdict

from .contracts import DATA, load
from .core import AS_OF, evaluate

FRAMEWORKS = ("soc2", "iso27001", "nist80053", "pci")


def collection_status(targets, matrix):
    samples = {row["control"]: row for row in matrix}
    counts = {"all": 0, "some": 0, "none": 0}
    gaps = []
    for (framework, ref), controls in sorted(targets.items()):
        current, outstanding = [], []
        for key in controls:
            row = samples[key]
            if row["receipt"] == "received":
                current.append(key)
            else:
                outstanding.append({"control": key, "sample": row["sample"],
                                    "receipt": row["receipt"]})
        if outstanding:
            counts["some" if current else "none"] += 1
            gaps.append({"framework": framework, "reference": ref,
                         "current_controls": current, "outstanding": outstanding})
        else:
            counts["all"] += 1
    return counts, gaps


def crosswalk(data):
    report = evaluate(data)
    targets = defaultdict(list)
    matrix = []
    current = set()
    for result in report["results"]:
        key = result["control"]
        control = report["controls"][key]
        refs = {}
        for framework in FRAMEWORKS:
            ref = control[framework]
            if not ref.strip() or ref != ref.strip():
                raise ValueError("invalid candidate reference")
            refs[framework] = ref
            targets[framework, ref].append(key)
        if result["receipt"] == "received":
            current.add(result["evidence"])
        matrix.append({
            "control": key, "objective": control["objective"], "asset": control["asset"],
            "owner": result["owner"], "test": result["test"], "candidate_targets": refs,
            "sample": result["evidence"], "receipt": result["receipt"],
            "local_result": result["status"],
        })
    receipts, gaps = collection_status(targets, matrix)
    repeated = [
        {"framework": framework, "reference": ref, "controls": controls}
        for (framework, ref), controls in sorted(targets.items()) if len(controls) > 1
    ]
    return {
        "synthetic": True, "as_of": AS_OF.isoformat(), "catalog_version": report["version"],
        "direction": "local_control_to_candidate_reference",
        "applicability": "UNDETERMINED", "equivalence": "NOT_ASSESSED",
        "distinct_controls": len(report["controls"]),
        "candidate_links": sum(map(len, targets.values())),
        "distinct_targets": len(targets),
        "target_receipts": receipts, "collection_gaps": gaps,
        "current_observations": len(current),
        "reviewed_links": 0, "verified_reuse": 0,
        "repeated_targets": repeated, "matrix": matrix,
    }


if __name__ == "__main__":
    print(json.dumps(crosswalk(load(DATA / "orion.json")), indent=2))

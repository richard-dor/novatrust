"""Project the proposed support safeguards into the shared control contract."""

import json

from novatrust.control_catalog import validate_catalog

from .workpaper import AS_OF, REVIEWS, SYSTEM, USE, resolve_inventory

CHECKS = {
    1: "Match every sent draft to a named human approval dated before dispatch.",
    2: "Compare urgent ticket routing by language and inspect all missed escalations.",
    3: "Replay the approved case set and compare deadlines to the cited policy revision.",
    4: "Test cross-tenant and same-tenant cross-case requests. Reject unrelated case notes.",
    5: "Trace each repeated complaint to a reviewed template and withdrawal decision.",
}


def record(key, **fields):
    return dict(id=key, revision=1, lifecycle="draft", origin="original",
                rights="original_public", provenance="Orion fictional support exercise v1",
                **fields)


def catalog():
    # Check that these workpapers still resolve against the approved inventory.
    config, service, _, _, _ = resolve_inventory()
    day = AS_OF.isoformat()
    data = dict(version="1.0", blueprint=config["blueprint_version"], synthetic=True,
                sources=[record(USE, publisher="Orion Dynamics", edition="1",
                                title="Proposed support drafting safeguards",
                                url="https://orion.example/support/drafts", kind="fictional",
                                retrieved=day, acquired=False, sha256=None)],
                requirements=[], applicability=[], objectives=[], mappings=[],
                implementations=[], procedures=[])
    for row in REVIEWS:
        key = f"{USE}-C{row.number:02}"
        evidence = f"{USE}-E{row.number:02}"
        data["requirements"].append(record(
            key + "-REQ", source=USE + "@1", native=key, locator=row.control,
            scope=[SYSTEM], local_text=None))
        data["applicability"].append(record(
            key + "-APP", requirement=key + "-REQ@1", scope=SYSTEM, basis="internal",
            state="undetermined", rationale=row.impact, reviewer="P006", effective=day,
            facts=["Staff review proposed support replies."],
            review_trigger="Change of provider, model or communication channel"))
        data["objectives"].append(record(
            key, statement=row.control, external_reference=None, authorization=None,
            domain="Support drafting", owner=service["owner"], rationale=row.impact,
            scope=[SYSTEM], mode="manual"))
        data["mappings"].append(record(
            key + "-MAP", focal=key + "@1", target=key + "-REQ@1",
            direction="focal_to_target", relation="supports", rationale=row.rationale,
            limitations="Internal design only. Operating evidence outstanding.",
            upstream_value=None, review="candidate", reviewer=None, reviewed_at=None))
        data["implementations"].append(record(
            key + "-IMP", objective=key + "@1", scope=SYSTEM, owner=service["owner"],
            applicability=key + "-APP@1", mapping=key + "-MAP@1", parameters=[],
            dependencies=[], inherits=None, effective=day, expires=None))
        data["procedures"].append(record(
            key + "-PROC", implementation=key + "-IMP@1", subject=SYSTEM,
            evidence_contract=f"{evidence} {row.evidence}", freshness_hours=24,
            mode="manual", code=None, steps=[
                "Obtain the dated evidence for the complete fictional review period.",
                CHECKS[row.number],
                "Mark incomplete evidence unknown. Record deviations for owner review.",
            ]))
    validate_catalog(data, export=True)
    return data


if __name__ == "__main__":
    print(json.dumps(catalog(), indent=2))

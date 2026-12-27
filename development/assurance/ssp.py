"""Generate an offline, fictional OSCAL SSP subset and its text view."""

import json
from hashlib import sha256
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

from jsonschema import Draft7Validator
from development.enclave import reconcile
from novatrust.contracts import DATA, load, reference
from novatrust.core import verify

HERE = Path(__file__).parent
PROFILE = ("https://raw.githubusercontent.com/18farchive/fedramp-automation/"
           "932d00381ecb07f2098e6d1978abc21b3000cbe6/dist/content/rev4/baselines/"
           "json/FedRAMP_rev4_MODERATE-baseline_profile.json")
TITLE = "Orion Dynamics · Fictional payment service · partial plan · historical Rev 4"
BOUNDARY = "Payment application, access gateway, managed terminals and audit store. External processor excluded."


def uid(name):
    return str(uuid5(NAMESPACE_URL, "https://example.invalid/orion/" + name))


def rows():
    catalog = load(DATA / "catalog.json")
    scenario = load(DATA / "orion.json")
    verify(scenario, catalog)
    for key, control in catalog["controls"].items():
        slot = "E" + key[-2:]
        reference(slot, scenario["evidence"])
        if not control["objective"].strip():
            raise ValueError("empty control objective")
        yield control["nist80053"].lower(), key, slot, control["objective"] + " on " + control["asset"] + "."
    bindings = {(key, resource) for key, resource, *_ in reconcile.RULES
                if resource in reconcile.RESOURCES}
    for row in (
        ("ac-11", "A3", "MD01", "Lock managed payment terminals after 15 idle minutes."),
        ("au-9", "L4", "AU01", "Restrict log deletion to the audit custodian."),
        ("au-5", "L3", "AU01", "Alert the duty officer if payment logging stops."),
        ("au-3", "L2", "AU01", "Record the actor on each payment event."),
        ("ac-17", "A1", "CA01", "Admit remote staff only from compliant managed devices."),
    ):
        if row[1:3] not in bindings:
            raise ValueError("unresolved supplemental evidence reference")
        yield row


def build():
    component = uid("payment")
    requirements = []
    for control, key, ref, text in rows():
        requirements.append({
            "uuid": uid(key), "control-id": control,
            "by-components": [{"uuid": uid("binding/" + key), "component-uuid": component,
                               "description": text, "remarks": f"{key} / {ref}"}]})
    return {"system-security-plan": {
        "uuid": uid("plan"),
        "metadata": {"title": TITLE, "last-modified": "2026-12-24T00:00:00Z",
                     "version": "0.1", "oscal-version": "1.1.3"},
        "import-profile": {"href": PROFILE},
        "system-characteristics": {
            "system-ids": [{"id": "ORION-PAY"}], "system-name": "Orion Pay",
            "description": "Processes fictional orders and records access events.",
            "system-information": {"information-types": [
                {"title": "Order metadata", "description": "Synthetic order identifiers."}]},
            "status": {"state": "under-development"},
            "authorization-boundary": {"description": BOUNDARY}},
        "system-implementation": {
            "users": [{"uuid": uid("staff"), "title": "Payment operators"}],
            "components": [{"uuid": component, "type": "service", "title": "Payment service",
                            "description": BOUNDARY, "status": {"state": "under-development"}}]},
        "control-implementation": {"description": "Design targets only. No authorization or assessment.",
                                   "implemented-requirements": requirements}}}


def validate(document):
    raw = (HERE / "schema.json").read_bytes()
    if sha256(raw).hexdigest() != "278f262699aa72f591bcbc2764ec990d4862cc9ba1f59e7b9da112154aaf58de":
        raise ValueError("schema changed")
    # Restrict XML names to an ASCII subset of the official Unicode pattern.
    # Python re cannot compile the two Unicode category escapes.
    schema = raw.decode().replace(r"\\p{L}", "[A-Za-z]").replace(r"\\p{N}", "[0-9]")
    Draft7Validator(json.loads(schema)).validate(document)
    plan = document["system-security-plan"]
    requirements = plan["control-implementation"]["implemented-requirements"]
    ids = [r["control-id"] for r in requirements]
    profile = (HERE / "moderate.txt").read_bytes()
    if sha256(profile).hexdigest() != "3470e8d0fd729ac0248a724a24cd67c11b72a6c21b52fbf7fd7a402ddcc2ce6d":
        raise ValueError("Moderate profile changed")
    moderate = profile.decode().splitlines()
    if len(ids) != 15 or len(set(ids)) != 15 or not set(ids).issubset(moderate):
        raise ValueError("invalid Moderate selection")
    # Only the pinned fictional system is supported. Bind all UUIDs, component
    # references, evidence identifiers and statements to its original records.
    if document != build():
        raise ValueError("plan differs from source records")


def render(document):
    validate(document)
    plan = document["system-security-plan"]
    controls = plan["control-implementation"]
    lines = [plan["metadata"]["title"], plan["system-characteristics"]["authorization-boundary"]["description"],
             controls["description"], ""]
    for row in controls["implemented-requirements"]:
        binding, = row["by-components"]
        lines.append(f'{row["control-id"]} | {binding["remarks"]} | {binding["description"]}')
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    import sys
    document = build()
    view = render(document)
    print(json.dumps(document, indent=2))
    sys.stderr.write(view)

"""M01 shared execution, M03/M13 access joins and M09 configuration checks."""

from datetime import date

from .contracts import CATALOG, DATA, RESULT, SCENARIO, load, reference, validate

AS_OF = date(2026, 12, 15)
# Version 2 samples one fixed subject per test. Bind slots independently of input.
CHECKS = {
    "enabled": ("SYS002", "A01"),
    "approved": ("SYS002", "A02"),
    "encrypted": ("SYS004", None),
    "private": ("SYS004", None),
    "logging": ("SYS003", None),
    "mfa": ("SYS002", "A02"),
    "tls": ("SYS001", None),
    "reviewed": ("SYS005", None),
    "restored": ("SYS001", None),
    "retained": ("SYS003", None),
}


def expected_source(asset, account):
    return ("access." if account else "cloud-config.") + asset


def verify(data, catalog):
    validate(SCENARIO, data)
    validate(CATALOG, catalog)
    people = data["people"]
    for person in people.values():
        if person["manager"] is not None:
            reference(person["manager"], people)
    for system in data["systems"].values():
        reference(system["owner"], people)
    for account in data["access"].values():
        reference(account["person"], people)
    for clause in catalog["clauses"].values():
        reference(clause["customer"], data["external"])
    for risk in catalog["risks"].values():
        reference(risk["obligation"], catalog["clauses"])
    controls = catalog["controls"]
    if len(controls) != len(CHECKS):
        raise ValueError("unexpected control count")
    for i, (test, (asset, account)) in enumerate(CHECKS.items(), 1):
        cid = f"CTL{i:02}"
        control = reference(cid, controls)
        reference(control["risk"], catalog["risks"])
        reference(asset, data["systems"])
        if (control["test"], control["asset"]) != (test, asset):
            raise ValueError("incorrect control binding")
        if account:
            reference(account, data["access"])
    for key, item in data["evidence"].items():
        slot = int(key[1:])
        if not 1 <= slot <= 20 or item["control"] != f"CTL{(slot - 1) % 10 + 1:02}":
            raise ValueError("incorrect evidence slot")
        test = controls[item["control"]]["test"]
        asset, account = CHECKS[test]
        if item["source"] != expected_source(asset, account):
            raise ValueError("incorrect evidence source")
        if item["asset"] != asset or item.get("account") != account:
            raise ValueError("incorrect evidence subject")
        if date.fromisoformat(item["date"]) > AS_OF:
            raise ValueError("future observation")


def outcome(test, observation, data):
    if not observation or observation["value"] is None:
        return "UNKNOWN", "missing"
    if observation["date"] != AS_OF.isoformat():
        return "UNKNOWN", "stale"
    ok = observation["value"]
    if test == "enabled":
        account = data["access"][observation["account"]]
        ok = not ok or data["people"][account["person"]]["active"]
    elif (
        test in ("approved", "mfa")
        and not data["access"][observation["account"]]["privileged"]
    ):
        return "UNKNOWN", "outside privileged sample"
    return ("PASS" if ok else "FAIL"), "received"


def policy(private, today, owner=None, expires=None):
    """M12 decision for a proposed public storage change, independent of findings."""
    if private is True:
        return "ALLOW"
    if private is False and owner and expires and expires > today:
        return "EXCEPTION"
    return "BLOCK"


def quality_gaps(row):
    if row.get("value") is None:
        return ["missing"]
    return [
        label
        for label, present in (
            ("stale", row["date"] != AS_OF.isoformat()),
            ("unreviewed", not row["reviewed"]),
            ("indirect or unknown source", row["reliability"] != "direct"),
            ("modified or unknown history", row["modifications"] != 0),
        )
        if present
    ]


def rank(evidence):
    rows = []
    for i in range(1, 21):
        key = f"E{i:02}"
        item = evidence.get(key, {})
        score = 0
        if item.get("value") is not None:
            score = 4 - len(quality_gaps(item))
        rows.append(dict(id=key, score=score, **item))
    return sorted(rows, key=lambda row: -row["score"])


def evaluate(data):
    catalog = load(DATA / "catalog.json")
    verify(data, catalog)
    results = []
    for i, cid in enumerate(sorted(catalog["controls"]), 11):
        control = catalog["controls"][cid]
        test = control["test"]
        asset, account = CHECKS[test]
        key = f"E{i}"
        item = data["evidence"].get(key)
        status, receipt = outcome(test, item, data)
        results.append(
            {
                "module": "M03" if account else "M09",
                "control": cid,
                "test": test,
                "subject": account or asset,
                "person": data["access"][account]["person"] if account else None,
                "owner": data["systems"][asset]["owner"],
                "source": expected_source(asset, account),
                "timestamp": f"{AS_OF}T23:59:59Z",
                "evidence": key,
                "status": status,
                "receipt": receipt,
                "observed": item["value"] if item else None,
            }
        )
    for row in results:
        validate(RESULT, row)
    exception = data.get("exception", {})
    owner = exception.get("owner")
    expires = None
    if exception:
        if (
            owner != data["systems"]["SYS004"]["owner"]
            or not data["people"][owner]["active"]
        ):
            raise ValueError("invalid storage exception owner")
        expires = date.fromisoformat(exception["expires"])
    proposal = data["proposal"]
    return dict(
        **catalog,
        synthetic=True,
        enterprise=data["enterprise"],
        results=results,
        proposal=proposal,
        storage_change=policy(proposal["private"], AS_OF, owner, expires),
        exception=exception,
        ranking=rank(data["evidence"]),
    )

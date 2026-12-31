"""Point-in-time structural checks and one synthetic deployment path."""

from collections import Counter
from datetime import datetime

from novatrust.identity import CLOCK, employee_code


def flag(row, name):
    value = row.get(name)
    if row.get("checked") != CLOCK or type(value) is not bool:
        return "UNKNOWN"
    return "PASS" if value else "FAIL"


def relation(value, targets):
    if not isinstance(value, str) or not value:
        return "UNKNOWN"
    return "PASS" if value in targets else "FAIL"


def interval(start, end, instant):
    try:
        a, b, c = map(datetime.fromisoformat, (start, end, instant))
        if any(v.tzinfo is None for v in (a, b, c)):
            return "UNKNOWN"
        return "PASS" if a <= c < b else "FAIL"
    except (ValueError, TypeError):
        return "UNKNOWN"


def checks(tables):
    active = {k for k, r in tables["hr.people"].items() if r["employment_status"] == "active"}
    for key, d in tables["devices"].items():
        for name in ("managed", "encrypted", "patched", "edr", "compliant"):
            yield key, "endpoint/" + name, flag(d, name)
        yield key, "endpoint/custodian", relation(d.get("custodian"), active)
        if d.get("family") == "shared_spare" and d.get("assigned") is None:
            yield key, "endpoint/assignment", "NOT_APPLICABLE"
        else:
            yield key, "endpoint/assignment", relation(d.get("assigned"), active)
    for key, r in tables["resources"].items():
        yield key, "cloud/monitored", flag(r, "monitored")
        if r["kind"] in ("dns", "edge", "waf", "alb"):
            yield key, "cloud/private", "HUMAN_REVIEW"
        else:
            yield key, "cloud/private", flag(r, "private")
    for key, g in tables["app.observed_grants"].items():
        yield key, "grant/principal", relation(g.get("principal_id"), tables["identity.bindings"])
        yield key, "grant/scope", relation(g.get("scope_id"), tables["local.scopes"])
        yield key, "grant/window", interval(g.get("valid_from"), g.get("valid_until"), CLOCK)
        yield key, "grant/cutoff", relation(g.get("observed_at"), {CLOCK})
    for key, a in tables["itsm.approvals"].items():
        yield key, "approval/request", relation(a.get("request_id"), tables["itsm.requests"])
        yield key, "approval/active", relation(a.get("approver_person_id"), active)


def summarize(rows):
    counts = {}
    for _, test, outcome in rows:
        counts.setdefault(test, Counter())[outcome] += 1
    return counts


def exposure(t, session):
    """Assess only the supplied path. Missing links never prove revocation."""
    try:
        identity = t["identity.bindings"][session["principal"]]
        person = t["hr.people"][identity["person_id"]]
        user = t["graph.users"][identity["provider_object_id"]]
        flow = t["workflows"][session["workflow"]]
        repo = t["github.repos"][flow["repo"]]
        trust = t["trusts"][flow["trust"]]
        target = t["resources"][trust["target"]]
        approver = t["hr.people"][session["approver"]]
        account = t["aws.accounts"][trust["account"]]
        expected = repo["id"] + ":environment:production"
        if not all((
            user["employeeId"] == employee_code(person["person_id"]),
            identity["principal_id"] == session["principal"],
            session["checked"] == CLOCK, session["federated_id"] == user["id"],
            session["repo"] == repo["id"], session["membership"] is True,
            session["role"] == "deployer", session["approved"] is True,
            approver["employment_status"] == "active",
            approver["person_id"] != person["person_id"],
            repo["protected"] is True, flow["branch"] == repo["branch"] == "main",
            flow["environment"] == "production", flow["permission"] == "deploy",
            trust["subject"] == flow["subject"] == expected,
            trust["issuer"] == "synthetic-github", trust["audience"] == "synthetic-sts",
            trust["role"] == "role/" + flow["id"], trust["action"] == "deploy",
            trust["target"] == flow["id"] + "/primary/fargate",
            target["account"] == account["id"], account["name"] == "production",
            target["checked"] == CLOCK, target["workflow"] == flow["id"],
            person["employment_status"] in ("active", "departed"),
            type(user["accountEnabled"]) is bool, type(session["active"]) is bool,
        )):
            return "UNKNOWN"
        if person["employment_status"] == "departed" and (
            user["accountEnabled"] or session["active"]
        ):
            return "FAIL"
        return "PASS"
    except (KeyError, TypeError):
        return "UNKNOWN"

"""Closed C2 contracts and independent checks on the synthetic snapshot."""

from collections import Counter, defaultdict

from .blueprint import APPROVED, keyed, require
from .contracts import load, record, validate
from .identity import AUTH, CLOCK, FIELDS, IAM, REG, ROLES, SEED, generate, uid


def field(dataset, name):
    if name in ("accountEnabled", "securityEnabled", "mailEnabled", "high_impact"):
        return {"type": "boolean"}
    if name in ("actions", "eligible_selector", "groupTypes"):
        return {"type": "array", "items": {"type": "string"}, "uniqueItems": True}
    rule = {"type": "string", "minLength": 1}
    if name.endswith(("_at", "_from", "_until", "DateTime")):
        rule.update(format="date-time", pattern="Z$")
    nullable = {
        "hr.people": {"team_id", "manager_person_id", "terminated_at"},
        "graph.users": {"employeeId", "department"},
        "graph.role_active": {"endDateTime"},
        "graph.oauth_grants": {"principalId"},
        "local.workload": {"migration"},
        "local.privilege": {"valid_until"},
        "identity.bindings": {
            "person_id",
            "owner_person_id",
            "agent_id",
            "valid_until",
        },
    }
    if name in nullable.get(dataset, ()):
        return {"anyOf": [rule, {"type": "null"}]}
    return rule


def schema(name):
    fields = {k: field(name, k) for k in FIELDS[name]}
    for key, choices in {
        "mode": ["app_only", "agent", "exception"],
        "state": ["eligible_pending_paw", "permanent_exception"],
        "approval_mode": ["baseline", "individual"],
        "credential_kind": ["noninteractive", "application"],
        "userType": ["Member", "Guest"],
        "employment_status": ["active", "departed"],
        "servicePrincipalType": ["Application"],
        "account_class": list(IAM["counts"]),
        "decision": ["approved"],
        "consentType": ["Principal", "AllPrincipals"],
        "principalType": ["User", "Group", "ServicePrincipal"],
    }.items():
        if key in fields:
            fields[key] = {"enum": choices}
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": f"urn:novatrust:c2:0.5:{name}",
        "type": "array",
        "items": record(**fields),
    }


def expectations(bp):
    """Derive reference budgets from approved inputs without invoking generation."""
    counts = IAM["counts"]
    n = bp["enterprise"]["active_employees"]
    return {
        "hr.people": n + bp["enterprise"]["departed_people"],
        "local.teams": sum(len(d["team_allocations"]) for d in bp["departments"]),
        "graph.users": sum(v for k, v in counts.items() if k.endswith("_user")),
        "graph.service_principals": sum(
            v for k, v in counts.items() if k.endswith("_principal")
        ),
        "identity.bindings": sum(counts.values()),
        "graph.groups": AUTH["organizational_groups"],
        "graph.group_members": 3 * n,
        "graph.managers": n - 1,
        "graph.role_active": len(AUTH["emergency_slots"]),
        "graph.role_eligibility": sum(
            s["role_template"] in ROLES for s in AUTH["named_admin_slots"]
        ),
        "local.privilege": counts["named_admin_user"] + counts["emergency_admin_user"],
        "local.workload": len(AUTH["nonhuman_slots"]),
        "local.sponsorship": counts["guest_user"],
        "policy.authorization": len(AUTH["roles"]),
        "graph.oauth_grants": 0,
        "graph.app_role_assignments": 0,
    }


def independent_access(rows, bp, bindings, people, active, users, sp):
    systems = keyed(bp["systems"])
    roles = keyed(AUTH["roles"])
    workload = keyed(AUTH["nonhuman_slots"], "slot")
    teams = keyed(rows["local.teams"], "team_id")
    slots = keyed(rows["local.privilege"], "slot")
    decisions = defaultdict(set)
    for a in rows["itsm.approvals"]:
        decisions[a["request_id"]].add(a["approver_person_id"])
    requests = keyed(rows["itsm.requests"], "request_id")
    actual = {(g["principal_id"], g["role_id"]): g for g in rows["app.observed_grants"]}
    require(len(actual) == len(rows["app.observed_grants"]), "duplicate grant")
    for anchor in bp["anchor_people"]:
        p = people[anchor["id"]]
        require(
            (
                p["manager_person_id"],
                p["department_id"],
                p["employment_status"] == "active",
            )
            == (anchor["manager"], anchor["department"], anchor["active"]),
            "anchor drift",
        )
    for spec in AUTH["named_admin_slots"]:
        slot = slots[spec["slot"]]
        p = bindings[slot["principal_id"]]["person_id"]
        require(
            p in active
            and people[p]["department_id"] == spec["department"]
            and teams[people[p]["team_id"]]["name"] == spec["team"]
            and (not spec["anchor_person"] or spec["anchor_person"] == p),
            "admin seat",
        )
        require(
            slot["role"] == spec["role_template"]
            and slot["scope_id"] == spec["scope_template"]
            and slot["state"] == "eligible_pending_paw",
            "privilege drift",
        )
    for key, b in bindings.items():
        kind = b["account_class"]
        obj = b["provider_object_id"]
        if kind in ("employee_user", "departed_user"):
            require(
                users[obj]["employeeId"] == b["person_id"]
                and users[obj]["accountEnabled"] == (b["person_id"] in active),
                "ordinary user",
            )
        if kind == "named_admin_user":
            continue
        if key in workload:
            w = workload[key]
            require(
                b["owner_person_id"] == w["owner"] and w["owner"] in active,
                "workload owner",
            )
            expected = systems[w["resource"]]["owner"] != w["owner"]
            require(
                (users if kind == "service_user" else sp)[obj]["accountEnabled"]
                == expected,
                "workload state",
            )
        if kind == "guest_user":
            require(
                b["owner_person_id"] in active and CLOCK < b["valid_until"],
                "guest sponsor",
            )
    for ticket, t in requests.items():
        key = t["requester_principal_id"]
        b = bindings[key]
        if b["account_class"] == "named_admin_user":
            continue
        role = t["role_id"]
        resource = t["resource_id"]
        if role in roles:
            template = roles[role]
            require(
                template["system"] == resource
                and b["account_class"] == "employee_user",
                "business scope",
            )
            owner = template["resource_owner"]
            actions = template["actions"]
        elif key in workload:
            w = workload[key]
            require(role == key and resource == w["resource"], "workload scope")
            owner = systems[resource]["owner"]
            actions = [w["action"]]
        else:
            require(
                b["account_class"] == "guest_user"
                and role == "COLLAB"
                and resource == "SYS015",
                "guest scope",
            )
            owner = systems[resource]["owner"]
            actions = ["read_shared"]
        authorized = owner not in (b["person_id"], b["owner_person_id"])
        require(
            decisions[ticket] == ({owner} if authorized else set()), "resource approval"
        )
        require(((key, role) in actual) == authorized, "observed provisioning")
        if authorized:
            require(actual[key, role]["actions"] == actions, "action drift")


def reconcile(rows):
    require(rows.keys() == FIELDS.keys(), "dataset coverage")
    for name, records in rows.items():
        validate(schema(name), records)
    for ds in REG["datasets"]:
        if ds["expected_count"] is not None:
            require(len(rows[ds["dataset"]]) == ds["expected_count"], ds["dataset"])
    bp = load(APPROVED)
    for name, count in expectations(bp).items():
        require(len(rows[name]) == count, name)
    people = keyed(rows["hr.people"], "person_id")
    active = {p for p, r in people.items() if r["employment_status"] == "active"}
    teams = keyed(rows["local.teams"], "team_id")
    budget = {
        (d["id"], t): n
        for d in bp["departments"]
        for t, n in d["team_allocations"].items()
    }
    require(
        Counter(
            (people[p]["department_id"], teams[people[p]["team_id"]]["name"])
            for p in active
        )
        == budget,
        "team seats",
    )
    for p, row in people.items():
        require((row["terminated_at"] is None) == (p in active), "termination")
        seen = set()
        while p != "P001":
            require(p not in seen, "cycle")
            seen.add(p)
            p = people[p]["manager_person_id"]
            require(p in active, "manager")
    bindings = keyed(rows["identity.bindings"], "principal_id")
    require(
        Counter(b["account_class"] for b in bindings.values()) == IAM["counts"],
        "classes",
    )
    users = keyed(rows["graph.users"])
    apps = keyed(rows["graph.applications"], "appId")
    sp = keyed(rows["graph.service_principals"])
    require(
        users.keys().isdisjoint(sp)
        and keyed(rows["identity.bindings"], "provider_object_id").keys()
        == users.keys() | sp.keys(),
        "principal coverage",
    )
    for obj, s in sp.items():
        require(
            s["appId"] in apps and len({obj, s["appId"], apps[s["appId"]]["id"]}) == 3,
            "client identity",
        )
    by_person = keyed([u for u in users.values() if u["employeeId"]], "employeeId")
    require(by_person.keys() == people.keys(), "ordinary coverage")
    groups = keyed(rows["graph.groups"])
    edges = defaultdict(list)
    for e in rows["graph.group_members"]:
        edges[e["member_id"]].append(groups[e["group_id"]]["displayName"])
    require(
        edges.keys() == {by_person[p]["id"] for p in active}, "membership population"
    )
    for p in active:
        d = people[p]["department_id"]
        require(
            sorted(edges[by_person[p]["id"]])
            == sorted(["ALL", d, d + "/" + teams[people[p]["team_id"]]["name"]]),
            "direct groups",
        )
    for b in bindings.values():
        if b["owner_person_id"]:
            require(b["owner_person_id"] in active, "owner")
        if b["valid_until"]:
            require(b["valid_from"] <= CLOCK < b["valid_until"], "expired")
    admins = {
        b["person_id"]
        for b in bindings.values()
        if b["account_class"] == "named_admin_user"
    }
    require(
        len(admins) == 13
        and admins <= active
        and bindings["A02"]["person_id"] == "P005"
        and by_person["P012"]["id"] == bindings["A01"]["provider_object_id"],
        "reserved",
    )
    emergency = {bindings[s]["provider_object_id"] for s in AUTH["emergency_slots"]}
    require(
        {r["principalId"] for r in rows["graph.role_active"]} == emergency,
        "emergency exception",
    )
    for r in rows["graph.role_eligibility"]:
        require(
            r["roleDefinitionId"] in ROLES.values()
            and r["startDateTime"] <= CLOCK < r["endDateTime"],
            "eligibility",
        )
    tickets = keyed(rows["itsm.requests"], "request_id")
    decisions = defaultdict(set)
    for a in rows["itsm.approvals"]:
        k = a["request_id"]
        b = bindings[tickets[k]["requester_principal_id"]]
        person = a["approver_person_id"]
        require(
            tickets[k]["requested_at"]
            <= a["decided_at"]
            <= tickets[k]["valid_from"]
            <= CLOCK
            < tickets[k]["valid_until"],
            "approval interval",
        )
        require(
            person in active
            and person not in (b["person_id"], b["owner_person_id"])
            and person not in decisions[k],
            "approval independence",
        )
        decisions[k].add(person)
    for slot in AUTH["named_admin_slots"]:
        key = "A02" if slot["slot"] == "ADM08" else slot["slot"]
        approved = decisions[uid("request", [key, slot["role_template"]])]
        require(
            len(approved) == 1 + slot["high_impact"]
            and approved <= set(slot["approver_person_candidates"]),
            "privileged approval",
        )
    roles = defaultdict(set)
    eligible = {
        (r["principal_id"], r["role_id"], r["scope_id"])
        for r in rows["local.eligibility"]
    }
    for g in rows["app.observed_grants"]:
        key, role = g["principal_id"], g["role_id"]
        k = uid("request", [key, role])
        t = tickets[k]
        require(
            decisions[k]
            and t["scope_id"] == g["scope_id"]
            and t["resource_id"] == g["system_id"]
            and t["valid_from"]
            <= g["valid_from"]
            <= CLOCK
            < g["valid_until"]
            <= t["valid_until"],
            "grant scope",
        )
        b = bindings[key]
        if b["person_id"]:
            require((key, role, g["scope_id"]) in eligible, "ineligible")
            roles[b["person_id"]].add(role)
        if b["agent_id"]:
            require(all(a.startswith("read_") for a in g["actions"]), "agent scope")
    for assigned in roles.values():
        require(not any(set(pair) <= assigned for pair in AUTH["sod"]), "SoD")
    require(
        len(rows["itsm.approvals"])
        == len(rows["app.observed_grants"])
        + sum(1 + s["high_impact"] for s in AUTH["named_admin_slots"]),
        "approval reconciliation",
    )
    independent_access(rows, bp, bindings, people, active, users, sp)
    return {k: len(v) for k, v in rows.items()}


def check(rows, seed=SEED):
    try:
        counts = reconcile(rows)
    except (KeyError, TypeError) as exc:
        raise ValueError("broken relationship") from exc
    # Exact replay also guards omissions and substitutions that conserve counts.
    require(rows == generate(seed), "snapshot differs from deterministic policy")
    return counts

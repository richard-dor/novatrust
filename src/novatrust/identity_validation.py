"""Closed C2 contracts and independent checks on the synthetic snapshot."""

from collections import Counter, defaultdict

from .blueprint import APPROVED, keyed, require
from .contracts import load, record, validate
from .identity import (
    AUTH,
    CLOCK,
    FIELDS,
    IAM,
    REG,
    ROLES,
    SEED,
    START,
    business_type,
    employee_code,
    generate,
    uid,
    until,
)


def field(dataset, name):
    if name in ("accountEnabled", "securityEnabled", "mailEnabled", "high_impact"):
        return {"type": "boolean"}
    if name in ("actions", "eligible_selector", "groupTypes"):
        return {"type": "array", "items": {"type": "string"}, "uniqueItems": True}
    rule = {"type": "string", "minLength": 1}
    if name.endswith(("_at", "_from", "_until", "DateTime")):
        rule.update(format="date-time", pattern="Z$")
    if name == "employeeId":
        rule["maxLength"] = 16
    nullable = {
        "local.agents": {"approval_id"},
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
        "scope_type": [
            "engagement",
            "tenant_inventory",
            "business_partition",
            "workload_partition",
            "collaboration_space",
        ],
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
        "local.agents": counts["agent_associated_principal"],
        "local.au": n - counts["named_admin_user"],
        "graph.owners": counts["application_service_principal"]
        + counts["agent_associated_principal"],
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
                users[obj]["employeeId"] == employee_code(b["person_id"])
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
    try:
        return _reconcile(rows)
    except (KeyError, TypeError, IndexError) as exc:
        raise ValueError("broken relationship") from exc


def _reconcile(rows):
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
        require(
            row["hired_at"] <= (row["terminated_at"] or CLOCK) <= CLOCK,
            "employment chronology",
        )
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
    keyed(rows["graph.service_principals"], "appId")
    keyed(rows["graph.applications"])
    require(len(apps) == len(sp), "registration coverage")
    for obj, s in sp.items():
        require(
            s["appId"] in apps and len({obj, s["appId"], apps[s["appId"]]["id"]}) == 3,
            "client identity",
        )
    by_person = {}
    codes = set()
    for key, b in bindings.items():
        obj = b["provider_object_id"]
        require(obj == uid("object", key), "provider object")
        require(
            (obj in users) == b["account_class"].endswith("_user"), "provider class"
        )
        if obj in sp:
            require(
                sp[obj]["appId"] == uid("client", key)
                and apps[sp[obj]["appId"]]["id"] == uid("registration", key),
                "registration link",
            )
        if b["account_class"] in ("employee_user", "departed_user"):
            p = b["person_id"]
            code = users[obj]["employeeId"]
            require(
                key == ("A01" if p == "P012" else "USR-" + p)
                and p not in by_person
                and code not in codes
                and code == employee_code(p)
                and (p in active) == (b["account_class"] == "employee_user"),
                "employee correlation",
            )
            codes.add(code)
            by_person[p] = users[obj]
        elif obj in users:
            require(users[obj]["employeeId"] is None, "nonemployee code")
    require(by_person.keys() == people.keys(), "ordinary coverage")
    scope_checks(rows, bp, bindings, people, teams, active)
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
    # Both ends must be ordinary provider objects, never HR IDs or aliases.
    managers = keyed(rows["graph.managers"], "user_id")
    expected_managers = {
        by_person[p]["id"]: by_person[people[p]["manager_person_id"]]["id"]
        for p in active
        if p != "P001"
    }
    require(
        {user: edge["manager_id"] for user, edge in managers.items()}
        == expected_managers,
        "directory manager relationship",
    )
    directory_checks(rows, bindings, by_person, active, admins, users)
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
    counts = reconcile(rows)
    # Exact replay also guards omissions and substitutions that conserve counts.
    require(rows == generate(seed), "snapshot differs from deterministic policy")
    return counts


def directory_checks(rows, bindings, ordinary, active, admins, users):
    au = "/administrativeUnits/" + uid("au", "AU-IT-SUPPORT")
    members = keyed(rows["local.au"], "user_id")
    require(
        members.keys() == {ordinary[p]["id"] for p in active - admins}
        and all(r["scope_id"] == au for r in members.values()),
        "AU population",
    )
    definitions = keyed(rows["graph.role_definitions"])
    require(
        {v["displayName"]: k for k, v in definitions.items()} == ROLES
        and len(definitions) == len(ROLES),
        "role definitions",
    )
    slots = keyed(rows["local.privilege"], "slot")
    keyed(rows["graph.role_eligibility"])
    keyed(rows["graph.role_active"])
    native = keyed(rows["graph.role_eligibility"], "principalId")
    tickets = keyed(rows["itsm.requests"], "request_id")
    for spec in AUTH["named_admin_slots"]:
        s = spec["slot"]
        key = "A02" if s == "ADM08" else s
        b = bindings[key]
        slot = slots[s]
        role = spec["role_template"]
        scope = spec["scope_template"]
        ticket = tickets[uid("request", [key, role])]
        end = until(IAM["policy"]["privilege_eligibility_days"])
        require(
            slot["principal_id"] == key
            and b["account_class"] == "named_admin_user"
            and slot["high_impact"] == spec["high_impact"]
            and slot["valid_from"] == ticket["valid_from"] == START
            and slot["valid_until"] == ticket["valid_until"] == end
            and ticket["role_id"] == role
            and ticket["requester_principal_id"] == key
            and ticket["scope_id"] == ticket["resource_id"] == scope,
            "admin authorization",
        )
        action = (
            "request_activation"
            if role in ROLES
            else "configure_noncredential_settings"
        )
        require(slot["actions"] == [action], "named privilege actions")
        if role in ROLES:
            r = native[b["provider_object_id"]]
            require(
                r["roleDefinitionId"] == ROLES[role]
                and r["directoryScopeId"] == (au if scope == "AU-IT-SUPPORT" else "/")
                and r["startDateTime"] == START
                and r["endDateTime"] == end,
                "directory eligibility",
            )
    custodians = {"P004", "P002"}
    require(
        custodians <= active
        and Counter(
            (edge["principal_id"], edge["custodian_person_id"])
            for edge in rows["local.custody"]
        )
        == Counter(
            (key, person) for key in AUTH["emergency_slots"] for person in custodians
        ),
        "emergency custody",
    )
    permanent = keyed(rows["graph.role_active"], "principalId")
    for key in AUTH["emergency_slots"]:
        b = bindings[key]
        require(
            users[b["provider_object_id"]]["accountEnabled"], "disabled emergency user"
        )
        require(slots[key]["actions"] == ["emergency_recovery"], "emergency actions")
        r = permanent[b["provider_object_id"]]
        slot = slots[key]
        require(
            b["account_class"] == "emergency_admin_user"
            and b["person_id"] is None
            and b["owner_person_id"] == "P007"
            and slot["principal_id"] == key
            and slot["state"] == "permanent_exception"
            and slot["scope_id"] == "tenant"
            and slot["role"] == "Global Administrator"
            and r["roleDefinitionId"] == ROLES["Global Administrator"]
            and r["directoryScopeId"] == "/"
            and r["startDateTime"] == slot["valid_from"] == START
            and r["endDateTime"] is slot["valid_until"] is None,
            "permanent emergency role",
        )
    owners = keyed(rows["graph.owners"], "service_principal_id")
    require(
        owners.keys() == keyed(rows["graph.service_principals"]).keys(),
        "owner coverage",
    )
    provider = keyed(rows["identity.bindings"], "provider_object_id")
    for obj, edge in owners.items():
        owner = provider[obj]["owner_person_id"]
        require(
            owner in active and edge["owner_id"] == ordinary[owner]["id"],
            "directory owner",
        )


def scope_checks(rows, bp, bindings, people, teams, active):
    resources = keyed(bp["systems"])
    scopes = keyed(rows["local.scopes"], "scope_id")
    roles = keyed(AUTH["roles"])
    eligible = keyed(rows["local.eligibility"], "scope_id")
    expected = set()
    policy = keyed(rows["policy.authorization"], "role_id")
    for role, r in roles.items():
        projected = policy[role]
        require(
            projected["system_id"] == r["system"]
            and projected["eligible_selector"] == r["eligible_selectors"]
            and projected["actions"] == r["actions"]
            and projected["scope"] == r["scope"]
            and projected["approval_mode"] == r["approval"],
            "authorization policy",
        )
        for p in active:
            dept = people[p]["department_id"]
            team = teams[people[p]["team_id"]]["name"]
            if not set(r["eligible_selectors"]).intersection(
                {"ALL", dept, dept + "/" + team, "PERSON:" + p}
            ):
                continue
            sid = uid("partition", [role, p])
            expected.add(sid)
            e = eligible[sid]
            require(
                e["principal_id"] == "USR-" + p
                and e["role_id"] == role
                and e["valid_from"] == START
                and e["valid_until"] == until(90),
                "local eligibility",
            )
    require(eligible.keys() == expected, "selector coverage")
    sponsors = keyed(rows["local.sponsorship"], "principal_id")
    guests = {k for k, b in bindings.items() if b["account_class"] == "guest_user"}
    require(sponsors.keys() == guests, "guest roster")
    for key in guests:
        r = sponsors[key]
        sid = uid("space", key)
        expected.add(sid)
        require(
            r["scope_id"] == sid
            and r["sponsor_person_id"] == bindings[key]["owner_person_id"] in active
            and r["valid_until"] == bindings[key]["valid_until"] == until(90),
            "guest boundary",
        )
    workloads = keyed(AUTH["nonhuman_slots"], "slot")
    expected.update(uid("partition", k) for k in workloads)
    require(scopes.keys() == expected, "scope coverage")
    for sid, s in scopes.items():
        key = s["principal_id"]
        role = s["role_id"]
        if sid in eligible:
            e = eligible[sid]
            require(
                key == e["principal_id"] and role == e["role_id"], "scope membership"
            )
            r = roles[role]
            policy = (
                business_type(role),
                r["system"],
                r["resource_owner"],
                r["actions"],
                r["scope"],
            )
        elif key in guests:
            require(
                role == "COLLAB" and sponsors[key]["scope_id"] == sid,
                "space membership",
            )
            policy = (
                "collaboration_space",
                "SYS015",
                resources["SYS015"]["owner"],
                ["read_shared"],
                AUTH["guest_policy"]["allowed"],
            )
        else:
            w = workloads[key]
            require(role == key and sid == uid("partition", key), "workload membership")
            policy = (
                "workload_partition",
                w["resource"],
                resources[w["resource"]]["owner"],
                [w["action"]],
                w["scope"],
            )
        require(
            tuple(
                s[f]
                for f in (
                    "scope_type",
                    "system_id",
                    "owner_person_id",
                    "actions",
                    "boundary",
                )
            )
            == policy
            and s["owner_person_id"] in active,
            "policy boundary",
        )
    requests = {}
    admin_requests = set()
    for t in rows["itsm.requests"]:
        key = t["requester_principal_id"]
        require(
            t["request_id"] == uid("request", [key, t["role_id"]]), "ticket identity"
        )
        if bindings[key]["account_class"] == "named_admin_user":
            require(key not in admin_requests, "duplicate admin request")
            admin_requests.add(key)
            continue
        sid = t["scope_id"]
        s = scopes[sid]
        end = (
            eligible[sid]["valid_until"]
            if sid in eligible
            else bindings[key]["valid_until"]
        )
        require(
            sid not in requests
            and key == s["principal_id"]
            and t["role_id"] == s["role_id"]
            and t["resource_id"] == s["system_id"]
            and t["valid_from"] == START
            and t["valid_until"] == end,
            "request boundary",
        )
        requests[sid] = t
    require(expected - eligible.keys() <= requests.keys(), "missing scoped request")
    # Individual selection may vary with seed. The permitted cardinality does not.
    candidates = Counter()
    selected = Counter()
    for sid, e in eligible.items():
        role = e["role_id"]
        if (
            roles[role]["approval"] == "baseline"
            or bindings[e["principal_id"]]["person_id"] == roles[role]["resource_owner"]
        ):
            require(sid in requests, "missing baseline or pending intent")
        else:
            candidates[role] += 1
            if sid in requests:
                selected[role] += 1
    require(selected == Counter(candidates.keys()), "individual selection cardinality")
    keyed(rows["app.observed_grants"], "grant_id")
    for g in rows["app.observed_grants"]:
        s = scopes[g["scope_id"]]
        require(
            g["principal_id"] == s["principal_id"]
            and g["role_id"] == s["role_id"]
            and g["system_id"] == s["system_id"]
            and g["actions"] == s["actions"]
            and g["observed_at"] == CLOCK,
            "grant boundary",
        )
    delegation_checks(rows, bindings, workloads, requests, resources, active)


def delegation_checks(rows, bindings, workloads, requests, resources, active):
    agents = keyed(rows["local.agents"], "principal_id")
    require(
        agents.keys()
        == {k for k, w in workloads.items() if w.get("delegation_required")},
        "agent coverage",
    )
    keyed(rows["local.agents"], "agent_id")
    approvals = keyed(rows["itsm.approvals"], "approval_id")
    jobs = keyed(rows["local.workload"], "principal_id")
    for key, b in bindings.items():
        if key not in agents:
            require(b["agent_id"] is None, "unexpected association")
    for key, w in workloads.items():
        b = bindings[key]
        job = jobs[key]
        # Provider user vs SP membership was checked against the binding above.
        if w["exception_required"]:
            expected = ("service_user", "exception", "noninteractive")
        elif w.get("delegation_required"):
            expected = ("agent_associated_principal", "agent", "application")
        else:
            expected = ("application_service_principal", "app_only", "application")
        require(
            (b["account_class"], job["mode"], job["credential_kind"]) == expected,
            "workload classification",
        )
        end = until(w["review_days"])
        partition = uid("partition", key)
        require(
            job["owner_person_id"] == w["owner"]
            and job["context"] == uid("job", key)
            and job["partition"] == partition
            and job["purpose"] == w["action"]
            and job["review_at"] == b["valid_until"] == end
            and b["valid_from"] == START,
            "job boundary",
        )
        if key not in agents:
            continue
        a = agents[key]
        resource = w["resource"]
        ticket = requests[partition]["request_id"]
        owner = resources[resource]["owner"]
        require(
            job["mode"] == "agent"
            and b["account_class"] == "agent_associated_principal"
            and a["agent_id"] == b["agent_id"] == uid("agent", key)
            and a["sponsor_person_id"] == w["owner"] in active,
            "agent linkage",
        )
        require(
            a["scope_id"] == partition
            and a["system_id"] == resource
            and a["action"] == w["action"]
            and a["action"].startswith("read_")
            and a["tool"] == resource + "/" + w["action"]
            and a["context"] == job["context"],
            "agent tool",
        )
        require(
            a["valid_from"] == START
            and a["valid_until"] == end
            and a["request_id"] == ticket,
            "delegation interval",
        )
        if owner == w["owner"]:
            require(a["approval_id"] is None, "pending delegation")
        else:
            decision = approvals[a["approval_id"]]
            require(
                decision["request_id"] == ticket
                and decision["approver_person_id"] == owner
                and a["approval_id"] == uid("decision", [ticket, owner]),
                "delegation approval",
            )

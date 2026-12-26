"""Deterministic synthetic S1 workforce and identity projections."""

import hashlib
import json
import uuid
from collections import defaultdict
from datetime import datetime, timedelta

from .blueprint import APPROVED, require, validate_blueprint
from .contracts import DATA, load

AUTH = load(DATA / "authorization-policy.v0.4.json")
IAM = load(DATA / "iam-policy.v0.2.json")
REG = load(DATA / "identity-contracts.v0.5.json")
CLOCK = REG["clock"]
SEED = REG["seed"]
START = "2026-12-14T00:00:00Z"
TENANT = "orion.example"
ROLES = {
    "Conditional Access Administrator": "b1be1c3e-b65d-4f19-8427-f6fa0d97feb9",
    "Exchange Administrator": "29232cdf-9323-42fd-ade2-1d097af3e4de",
    "Global Administrator": "62e90394-69f5-4237-9190-012177145e10",
    "Helpdesk Administrator": "729827e3-9c14-49f7-bb1b-9608f156bbb8",
    "Intune Administrator": "3a2c62db-5318-420d-8d74-23affee5d9d5",
    "Privileged Role Administrator": "e8611ab8-c189-46e8-94e1-60213ab1f814",
    "Security Administrator": "194ae4cb-b126-40b2-bd5b-6091b380977d",
    "User Administrator": "fe930be7-5e62-47db-91af-98c3a49a38b1",
}
FIELDS = {d["dataset"]: d["fields"] for d in REG["datasets"]}
FIELDS.update(
    {
        k: v.split()
        for k, v in {
            "graph.applications": "id appId displayName",
            "graph.managers": "user_id manager_id",
            "graph.owners": "service_principal_id owner_id",
            "graph.role_definitions": "id displayName",
            "local.scopes": "scope_id scope_type system_id owner_person_id principal_id role_id actions boundary",
            "local.agents": "agent_id sponsor_person_id principal_id tool action system_id scope_id context valid_from valid_until request_id approval_id",
            "local.privilege": "slot principal_id role scope_id high_impact state purpose actions review_at valid_from valid_until",
            "local.custody": "principal_id custodian_person_id",
            "local.au": "scope_id user_id",
            "local.workload": "principal_id owner_person_id mode purpose partition context review_at migration credential_kind",
            "local.sponsorship": "principal_id sponsor_person_id scope_id valid_until",
            "local.eligibility": "principal_id role_id scope_id valid_from valid_until",
            "local.teams": "team_id department_id name lead_person_id",
        }.items()
    }
)


def canonical(obj):
    return json.dumps(
        obj, ensure_ascii=False, separators=(",", ":"), sort_keys=True, allow_nan=False
    ).encode()


def digest(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()


def uid(kind, key):
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, f"{TENANT}/{kind}/{key}"))


def until(days):
    return (datetime.fromisoformat(START) + timedelta(days=days)).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )


def workforce(bp, seed, emit):
    teams = defaultdict(list)
    people = {}
    for a in bp["anchor_people"]:
        p = a["id"]
        team = bp["anchor_team_assignments"].get(p)
        people[p] = (a["department"], team, a["manager"], a["active"])
        if team:
            teams[a["department"], team].append(p)
    for dept in sorted(bp["departments"], key=lambda x: x["id"]):
        d = dept["id"]
        for t, n in sorted(dept["team_allocations"].items()):
            members = teams[d, t]
            new = [
                f"PER-{digest([seed, 'seat', d, t, i])[:14]}"
                for i in range(n - len(members))
            ]
            lead = (
                min(members)
                if members
                else new[0]
                if n >= 5
                else dept["accountable_person"]
            )
            emit("local.teams", uid("team", [d, t]), d, t, lead)
            for p in new:
                people[p] = (
                    d,
                    t,
                    dept["accountable_person"] if p == lead else lead,
                    True,
                )
            members.extend(new)
    for i in range(
        bp["enterprise"]["departed_people"] - sum(not v[3] for v in people.values())
    ):
        d, t = sorted(teams)[i % len(teams)]
        people["LEFT-" + digest([seed, "former", i])[:14]] = (
            d,
            t,
            teams[d, t][0],
            False,
        )
    for p, (d, t, m, active) in people.items():
        emit(
            "hr.people",
            p,
            d,
            uid("team", [d, t]) if t else None,
            m,
            "active" if active else "departed",
            "2024-01-01T00:00:00Z",
            None if active else "2026-11-01T00:00:00Z",
        )
    return people, teams


def employee_code(person):
    return "E" + digest(["graph.employeeId", person])[:15]


def business_type(role):
    if role.startswith("AUDIT-"):
        return "engagement"
    if role in {"ENG-AWS-READ", "IT-IDENTITY-READ", "IT-DEVICE-READ", "SEC-POSTURE"}:
        return "tenant_inventory"
    return "business_partition"


def generate(seed=SEED):
    require(type(seed) is int and 0 <= seed < 2**63, "seed")
    require(
        digest([AUTH, IAM, REG])
        == "3ad0a6a8d7f68476687c6138e24d418d5804382e186f279fc6b3fadff81c751d",
        "C2 policy drift",
    )
    bp = load(APPROVED)
    validate_blueprint(bp)
    rows = {name: [] for name in FIELDS}

    def emit(name, *args):
        rows[name].append(dict(zip(FIELDS[name], args, strict=True)))

    people, teams = workforce(bp, seed, emit)
    require(
        len({employee_code(p) for p in people}) == len(people), "employeeId collision"
    )
    active = {p for p, v in people.items() if v[3]}

    def ordinary(p):
        return "A01" if p == "P012" else "USR-" + p

    def user(p):
        return uid("object", ordinary(p))

    def bind(key, kind, p=None, owner=None, end=None, agent=None, enabled=True):
        obj = uid("object", key)
        emit("identity.bindings", key, obj, kind, p, owner, agent, START, end)
        if kind.endswith("_user"):
            emp = kind in ("employee_user", "departed_user")
            emit(
                "graph.users",
                obj,
                key.lower() + "@" + TENANT,
                employee_code(p) if emp else None,
                enabled and kind != "departed_user",
                "Guest" if kind == "guest_user" else "Member",
                people[p][0] if emp else None,
            )
        else:
            app = uid("client", key)
            emit("graph.service_principals", obj, app, key, "Application", enabled)
            emit("graph.applications", uid("registration", key), app, key)
            emit("graph.owners", obj, user(owner))
        return obj

    groups = set()
    for p, (d, t, m, enabled) in people.items():
        obj = bind(ordinary(p), "employee_user" if enabled else "departed_user", p)
        if not enabled:
            continue
        if m:
            emit("graph.managers", obj, user(m))
        for name in ("ALL", d, d + "/" + t):
            groups.add(name)
            emit("graph.group_members", uid("group", name), obj)
    for name in groups:
        emit("graph.groups", uid("group", name), name, True, False, [])

    def request(key, role, resource, scope, end, approvers, actions=None):
        ticket = uid("request", [key, role])
        emit(
            "itsm.requests",
            ticket,
            key,
            role,
            resource,
            scope,
            "2026-12-12T00:00:00Z",
            START,
            end,
        )
        for person in approvers:
            emit(
                "itsm.approvals",
                uid("decision", [ticket, person]),
                ticket,
                person,
                "approved",
                "2026-12-13T00:00:00Z",
            )
        if actions and approvers:
            emit(
                "app.observed_grants",
                uid("grant", ticket),
                key,
                resource,
                role,
                scope,
                actions,
                CLOCK,
                START,
                end,
            )

    admins = set()
    au = "/administrativeUnits/" + uid("au", "AU-IT-SUPPORT")
    for role, rid in ROLES.items():
        emit("graph.role_definitions", rid, role)
    for slot in AUTH["named_admin_slots"]:
        s = slot["slot"]
        p = slot["anchor_person"]
        if not p:
            candidates = sorted(
                set(teams[slot["department"], slot["team"]])
                - admins
                - set(bp["anchor_team_assignments"])
            )
            require(candidates, "no available admin seat")
            p = candidates[0]
        admins.add(p)
        key = "A02" if s == "ADM08" else s
        obj = bind(key, "named_admin_user", p)
        role = slot["role_template"]
        scope = slot["scope_template"]
        high = slot["high_impact"]
        end = until(IAM["policy"]["privilege_eligibility_days"])
        request(
            key,
            role,
            scope,
            scope,
            end,
            slot["approver_person_candidates"][: 2 if high else 1],
        )
        emit(
            "local.privilege",
            s,
            key,
            role,
            scope,
            high,
            "eligible_pending_paw",
            {
                "ADM07": "Coordinate tenant security incident containment",
                "ADM08": "Maintain incident response security settings",
            }.get(s, f"Maintain {scope} under {role} duty"),
            ["request_activation"]
            if role in ROLES
            else ["configure_noncredential_settings"],
            until(30),
            START,
            end,
        )
        if role in ROLES:
            emit(
                "graph.role_eligibility",
                uid("eligible", s),
                obj,
                ROLES[role],
                au if scope == "AU-IT-SUPPORT" else "/",
                START,
                end,
            )
    for p in active - admins:
        emit("local.au", au, user(p))
    for key in AUTH["emergency_slots"]:
        obj = bind(key, "emergency_admin_user", owner="P007")
        role = "Global Administrator"
        emit(
            "local.privilege",
            key,
            key,
            role,
            "tenant",
            True,
            "permanent_exception",
            "Recover tenant during administrative lockout",
            ["emergency_recovery"],
            until(90),
            START,
            None,
        )
        emit(
            "graph.role_active", uid("active", key), obj, ROLES[role], "/", START, None
        )
        for custodian in ("P004", "P002"):
            emit("local.custody", key, custodian)
    for r in AUTH["roles"]:
        role = r["id"]
        emit(
            "policy.authorization",
            role,
            r["system"],
            r["eligible_selectors"],
            r["actions"],
            r["scope"],
            r["approval"],
        )
        selected = False
        for p in sorted(active, key=lambda x: digest([seed, role, x])):
            d, t = people[p][:2]
            if not {"ALL", d, d + "/" + t, "PERSON:" + p}.intersection(
                r["eligible_selectors"]
            ):
                continue
            scope = uid("partition", [role, p])
            end = until(90)
            emit(
                "local.scopes",
                scope,
                business_type(role),
                r["system"],
                r["resource_owner"],
                ordinary(p),
                role,
                r["actions"],
                r["scope"],
            )
            emit("local.eligibility", ordinary(p), role, scope, START, end)
            if selected and r["approval"] == "individual" and p != r["resource_owner"]:
                continue
            owner = r["resource_owner"]
            request(
                ordinary(p),
                role,
                r["system"],
                scope,
                end,
                [] if owner == p else [owner],
                r["actions"],
            )
            selected = selected or owner != p
    for i in range(AUTH["guest_policy"]["count"]):
        key = f"GUEST{i + 1:02}"
        scope = uid("space", key)
        bind(key, "guest_user", owner="P013", end=until(90))
        emit(
            "local.scopes",
            scope,
            "collaboration_space",
            "SYS015",
            "P007",
            key,
            "COLLAB",
            ["read_shared"],
            AUTH["guest_policy"]["allowed"],
        )
        emit("local.sponsorship", key, "P013", scope, until(90))
        request(key, "COLLAB", "SYS015", scope, until(90), ["P007"], ["read_shared"])
    systems = {s["id"]: s["owner"] for s in bp["systems"]}
    for w in AUTH["nonhuman_slots"]:
        key = w["slot"]
        owner = w["owner"]
        resource = w["resource"]
        agent = w.get("delegation_required", False)
        svc = w["exception_required"]
        kind = (
            "service_user"
            if svc
            else "agent_associated_principal"
            if agent
            else "application_service_principal"
        )
        end = until(w["review_days"])
        partition = uid("partition", key)
        independent = systems[resource] != owner
        emit(
            "local.scopes",
            partition,
            "workload_partition",
            resource,
            systems[resource],
            key,
            key,
            [w["action"]],
            w["scope"],
        )
        if agent:
            ticket = uid("request", [key, key])
            emit(
                "local.agents",
                uid("agent", key),
                owner,
                key,
                resource + "/" + w["action"],
                w["action"],
                resource,
                partition,
                uid("job", key),
                START,
                end,
                ticket,
                uid("decision", [ticket, systems[resource]]) if independent else None,
            )
        bind(
            key,
            kind,
            enabled=independent,
            owner=owner,
            end=end,
            agent=uid("agent", key) if agent else None,
        )
        emit(
            "local.workload",
            key,
            owner,
            "exception" if svc else "agent" if agent else "app_only",
            w["action"],
            partition,
            uid("job", key),
            end,
            "replace with workload principal" if svc else None,
            "noninteractive" if svc else "application",
        )
        request(
            key,
            key,
            resource,
            partition,
            end,
            [systems[resource]] if independent else [],
            [w["action"]],
        )
    return {k: sorted(v, key=canonical) for k, v in rows.items()}

"""Validate synthetic enterprise inputs without generating people, resources or evidence."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from jsonschema import ValidationError

from .blueprint_schema import BLUEPRINT, GENERIC_BLUEPRINT
from .contracts import DATA, load, validate

APPROVED = DATA / "orion-enterprise-blueprint.v1.json"
HANDOFF_SHA256 = "c3ebdddd24cc987c9166d56dcc84660236eafa4056c0347bcd23c4d5014aba62"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def keyed(rows, key="id"):
    result = {row[key]: row for row in rows}
    require(len(result) == len(rows), f"duplicate {key}")
    return result


def organization(config):
    people = keyed(config["anchor_people"])
    departments = keyed(config["departments"])
    active = {pid for pid, p in people.items() if p["active"]}
    governance = config["governance"]
    root = governance["risk_acceptance_authority"]
    require(
        root in config["executive_ids"]
        and root in active
        and people[root]["manager"] is None,
        "invalid executive root",
    )
    require(set(config["executive_ids"]) <= active, "inactive executive")
    teams = config["anchor_team_assignments"]
    require(teams.keys() == active, "team assignments must cover active anchors only")
    require(
        len(people) - len(active) <= config["enterprise"]["departed_people"],
        "departed anchors exceed population",
    )
    seats = Counter()
    rooted = {root}
    for pid, person in people.items():
        dept = person["department"]
        require(dept in departments, "unknown department")
        if pid in active:
            seats[dept, teams[pid]] += 1
        seen = set()
        while pid not in rooted:
            require(pid not in seen, "administrative reporting cycle")
            seen.add(pid)
            pid = people[pid]["manager"]
            require(pid in active, "missing or inactive manager")

        rooted.update(seen)

    total = 0
    for did, department in departments.items():
        leader = department["accountable_person"]
        require(
            leader in active and people[leader]["department"] == did,
            "invalid department lead",
        )
        size = department["active_headcount"]
        require(
            sum(department["team_allocations"].values()) == size,
            "team allocation mismatch",
        )
        total += size
    for (dept, team), count in seats.items():
        require(
            count <= departments[dept]["team_allocations"].get(team, 0),
            "invalid anchor allocation",
        )
    require(total == config["enterprise"]["active_employees"], "headcount mismatch")
    lines = [
        governance[f"{name}_line_departments"] for name in ("first", "second", "third")
    ]
    require(
        Counter(d for line in lines for d in line) == Counter(departments.keys()),
        "invalid line separation",
    )
    require(people[root]["department"] in lines[0], "invalid executive line")
    lead = governance["second_line_lead"]
    require(
        lead in active
        and people[lead]["department"] in lines[1]
        and people[lead]["manager"] == root,
        "invalid second line",
    )
    functional = governance["audit_functional_reporting"]
    administrative = governance["audit_administrative_reporting"]
    committee = governance["audit_committee_id"]
    require(
        governance["board_id"] not in people
        and committee not in people
        and committee != governance["board_id"],
        "invalid audit committee",
    )
    require(
        functional.keys()
        == administrative.keys()
        == {departments[d]["accountable_person"] for d in lines[2]},
        "audit lead mismatch",
    )
    for auditor in functional:
        require(
            functional[auditor] == committee
            and administrative[auditor] == people[auditor]["manager"] == root,
            "invalid audit reporting",
        )
    return active


def check_reserved_accounts(config):
    """Reserve existing person-bound slots without inferring access grants."""
    people = keyed(config["anchor_people"])
    holders = {"employee_user": set(), "departed_user": set(), "admin_user": set()}
    for account in keyed(config["reserved_legacy_accounts"]).values():
        person = account["person"]
        require(person in people, "unknown account person")
        active = people[person]["active"]
        if account["privileged"]:
            require(active, "departed person cannot reserve an admin account")
            kind = "admin_user"
        else:
            kind = "employee_user" if active else "departed_user"
        require(person not in holders[kind], "conflicting reserved account bindings")
        holders[kind].add(person)
    for kind, reserved in holders.items():
        require(
            len(reserved) <= config["identity_counts"][kind],
            f"reserved accounts exceed {kind} budget",
        )


def relationships(config, active):
    model = config["commercial_model"]
    systems = keyed(config["systems"])
    services = keyed(model["business_services"])
    actors = keyed(config["external_actors"])
    segments = keyed(model["segments"])
    keyed(model["applicability_hypotheses"], "source")
    check_reserved_accounts(config)
    for system in systems.values():
        require(system["owner"] in active, "inactive or missing system owner")
    require(systems.keys().isdisjoint(services), "ambiguous system/service scope")
    for service in services.values():
        require(service["owner"] in active, "inactive or missing service owner")
        require(set(service["systems"]) <= systems.keys(), "unknown service system")
    for field, value in model["payment_boundary"].items():
        if field.endswith("_owner"):
            require(value in active, "invalid payment owner")
    included = Counter()
    for actor, customer in keyed(model["customer_actors"], "actor_id").items():
        require(actor in actors, "unknown customer actor")
        if customer["included_in_active_accounts"] or customer["segment"] is not None:
            require(customer["segment"] in segments, "unknown customer segment")
        if customer["included_in_active_accounts"]:
            included[customer["segment"]] += 1
    for segment, count in included.items():
        require(count <= segments[segment]["accounts"], "customer population mismatch")
    for inventory in (config["aws"]["accounts"], config["github_repositories"]):
        keyed(inventory)
        keyed(inventory, "name")


def economics(model):
    accounts = volume = subscriptions = fee_units = 0
    for segment in model["segments"]:
        count = segment["accounts"]
        eligible = count * segment["annual_eligible_volume_per_account_usd"]
        accounts += count
        volume += eligible
        subscriptions += count * segment["monthly_platform_fee_per_account_usd"] * 12
        fee_units += eligible * segment["orchestration_fee_bps"]
    fees, remainder = divmod(fee_units, 10000)
    revenue = subscriptions + fees + model["professional_services_annual_usd"]
    cost = sum(model["annual_operating_costs_usd"].values())
    require(remainder == 0, "fractional annual fee in USD")
    return {
        "merchants": accounts,
        "eligible_usd": volume,
        "subscriptions_usd": subscriptions,
        "fees_usd": fees,
        "revenue_usd": revenue,
        "cost_usd": cost,
        "surplus_usd": revenue - cost,
    }


def check_profile(value, approved, path=""):
    """Reject balanced drift in approved S1 assumptions. Registries are keyed, not positional."""
    if isinstance(approved, list) and approved and isinstance(approved[0], dict):
        for key in ("id", "actor_id", "source"):
            if key in approved[0]:
                value, approved = keyed(value, key), keyed(approved, key)
                break
    if isinstance(approved, dict):
        require(value.keys() == approved.keys(), f"unexpected registry keys at {path}")
        for key, expected in approved.items():
            check_profile(value[key], expected, f"{path}/{key}")
    elif isinstance(approved, list) and path.endswith(
        ("_ids", "_departments", "/systems", "/lanes")
    ):
        require(set(value) == set(approved), f"membership drift at {path}")
    else:
        require(
            type(value) is type(approved) and value == approved,
            f"approved S1 mismatch at {path}",
        )


def check_numbers(value, path=()):
    # JSON Schema also accepts integral floats. Never use them in arithmetic.
    if isinstance(value, dict):
        for key, child in value.items():
            check_numbers(child, (*path, key))
    elif isinstance(value, list):
        for child in value:
            check_numbers(child, path)
    elif isinstance(value, float):
        require(
            path
            == (
                "commercial_model",
                "commitment_targets",
                "api_monthly_availability_percent",
            )
            and 0 <= value <= 100,
            "integer literal required outside availability percentage",
        )


def enterprise_totals(config):
    check_numbers(config)
    scale = config["scale_profiles"]
    require(1 == scale["S1"] < scale["S2"] < scale["S3"], "invalid scale factors")
    active = organization(config)
    relationships(config, active)
    counts = config["identity_counts"]
    enterprise = config["enterprise"]
    identities = sum(counts.values())
    endpoints = sum(config["endpoint_counts"].values())
    require(
        counts["employee_user"] == enterprise["active_employees"]
        and counts["departed_user"] == enterprise["departed_people"],
        "identity population mismatch",
    )
    laptops = sum(
        n for kind, n in config["endpoint_counts"].items() if kind.endswith("_laptop")
    )
    require(laptops >= enterprise["active_employees"], "insufficient primary laptops")
    require(
        config["reviewed_mapped_source_minimum"] <= config["source_target"],
        "invalid source minimum",
    )
    totals = economics(config["commercial_model"])
    return dict(
        employees=enterprise["active_employees"],
        executives=len(config["executive_ids"]),
        departments=len(config["departments"]),
        identities=identities,
        endpoints=endpoints,
        aws_accounts=len(config["aws"]["accounts"]),
        repositories=len(config["github_repositories"]),
        systems=len(config["systems"]),
        services=len(config["commercial_model"]["business_services"]),
        **totals,
    )


def validate_generic_blueprint(config):
    """Check the supported contract family without granting profile approval."""
    validate(GENERIC_BLUEPRINT, config)
    return enterprise_totals(config)


def validate_blueprint(config):
    """Validate the Orion profile, including approval and packaged S0 joins."""
    validate(BLUEPRINT, config)
    totals = enterprise_totals(config)
    legacy = load(DATA / "orion.json")
    accounts = keyed(config["reserved_legacy_accounts"])
    require(
        accounts == {aid: dict(id=aid, **a) for aid, a in legacy["access"].items()},
        "legacy account drift",
    )
    systems = keyed(config["systems"])
    for sid, system in legacy["systems"].items():
        require(
            sid in systems and systems[sid]["owner"] == system["owner"],
            "legacy ownership drift",
        )
    require(
        (
            totals["employees"],
            config["enterprise"]["departed_people"],
            totals["identities"],
            totals["endpoints"],
        )
        == (250, 25, 370, 340),
        "inventory totals mismatch",
    )
    require(
        (
            totals["merchants"],
            totals["eligible_usd"],
            totals["subscriptions_usd"],
            totals["fees_usd"],
            totals["revenue_usd"],
            totals["cost_usd"],
        )
        == (700, 5_700_000_000, 27_000_000, 20_100_000, 50_000_000, 45_500_000),
        "approved commercial totals mismatch",
    )
    # An edited installed fixture must never become its own approval reference.
    reference = APPROVED.read_bytes()
    require(
        hashlib.sha256(reference).hexdigest() == HANDOFF_SHA256,
        "packaged S1 reference differs from approved handoff",
    )
    check_profile(config, json.loads(reference))
    return totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, nargs="?", default=APPROVED)
    parser.add_argument(
        "--schema", action="store_true", help="Print the JSON Schema and exit"
    )
    parser.add_argument(
        "--generic",
        action="store_true",
        help="Check family rules only, without Orion approval",
    )
    args = parser.parse_args()
    if args.schema:
        print(json.dumps(GENERIC_BLUEPRINT if args.generic else BLUEPRINT, indent=2))
        return
    try:
        config = load(args.path)
        validator = validate_generic_blueprint if args.generic else validate_blueprint
        totals = validator(config)
    except ValidationError as exc:
        parser.error(f"schema violation ({exc.validator}) at {exc.json_path}")
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc))
    mode = "GENERIC " if args.generic else ""
    print(
        f"{mode}VALID {config['id']} v{config['blueprint_version']} synthetic targets"
    )
    print(" ".join(f"{k}={v}" for k, v in totals.items()))


if __name__ == "__main__":
    main()

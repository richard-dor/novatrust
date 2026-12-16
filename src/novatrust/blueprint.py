"""Validate the S1 design input without generating people, resources or evidence."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from jsonschema import ValidationError

from .blueprint_schema import BLUEPRINT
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
        root in active and people[root]["manager"] is None, "invalid executive root"
    )
    require(set(config["executive_ids"]) <= active, "inactive executive")
    teams = config["anchor_team_assignments"]
    require(teams.keys() == active, "team assignments must cover active anchors only")
    seats = Counter()
    for pid, person in people.items():
        dept = person["department"]
        require(dept in departments, "unknown department")
        if pid in active:
            seats[dept, teams[pid]] += 1
        seen = set()
        while pid != root:
            require(pid not in seen, "administrative reporting cycle")
            seen.add(pid)
            pid = people[pid]["manager"]
            require(pid in active, "missing or inactive manager")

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
    require(
        total == config["enterprise"]["active_employees"] == 250, "headcount mismatch"
    )
    lines = [
        governance[f"{name}_line_departments"] for name in ("first", "second", "third")
    ]
    require(
        Counter(d for line in lines for d in line) == Counter(departments.keys()),
        "invalid line separation",
    )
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
        committee not in people and committee != governance["board_id"],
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


def relationships(config, active):
    model = config["commercial_model"]
    systems = keyed(config["systems"])
    services = keyed(model["business_services"])
    actors = keyed(config["external_actors"])
    segments = keyed(model["segments"])
    legacy = load(DATA / "orion.json")
    accounts = keyed(config["reserved_legacy_accounts"])
    require(
        accounts == {aid: dict(id=aid, **a) for aid, a in legacy["access"].items()},
        "legacy account drift",
    )
    for sid, system in systems.items():
        require(system["owner"] in active, "inactive or missing system owner")
        if sid in legacy["systems"]:
            require(
                system["owner"] == legacy["systems"][sid]["owner"],
                "legacy ownership drift",
            )
    for service in services.values():
        require(service["owner"] in active, "inactive or missing service owner")
        require(set(service["systems"]) <= systems.keys(), "unknown service system")
    for field, value in model["payment_boundary"].items():
        if field.endswith("_owner"):
            require(value in active, "invalid payment owner")
    for actor, customer in keyed(model["customer_actors"], "actor_id").items():
        require(actor in actors, "unknown customer actor")
        if customer["included_in_active_accounts"] or customer["segment"] is not None:
            require(customer["segment"] in segments, "unknown customer segment")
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
    require(
        (accounts, volume) == (700, 5_700_000_000),
        "merchant population or volume mismatch",
    )
    require(
        (subscriptions, fees, remainder) == (27_000_000, 20_100_000, 0),
        "subscription or fee mismatch",
    )
    require((revenue, cost) == (50_000_000, 45_500_000), "revenue or cost mismatch")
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


def validate_blueprint(config):
    validate(BLUEPRINT, config)
    active = organization(config)
    relationships(config, active)
    counts = config["identity_counts"]
    enterprise = config["enterprise"]
    identities = sum(counts.values())
    endpoints = sum(config["endpoint_counts"].values())
    require(
        counts["employee_user"] == enterprise["active_employees"]
        and counts["departed_user"] == enterprise["departed_people"] == 25,
        "identity population mismatch",
    )
    require((identities, endpoints) == (370, 340), "inventory totals mismatch")
    totals = economics(config["commercial_model"])
    # An edited installed fixture must never become its own approval reference.
    reference = APPROVED.read_text(encoding="utf-8")
    require(
        hashlib.sha256(reference.encode()).hexdigest() == HANDOFF_SHA256,
        "packaged S1 reference differs from approved handoff",
    )
    check_profile(config, json.loads(reference))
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, nargs="?", default=APPROVED)
    parser.add_argument(
        "--schema", action="store_true", help="Print the JSON Schema and exit"
    )
    args = parser.parse_args()
    if args.schema:
        print(json.dumps(BLUEPRINT, indent=2))
        return
    try:
        config = load(args.path)
        totals = validate_blueprint(config)
    except ValidationError as exc:
        parser.error(f"schema violation ({exc.validator}) at {exc.json_path}")
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc))
    print(f"VALID {config['id']} v{config['blueprint_version']} synthetic targets")
    print(" ".join(f"{k}={v}" for k, v in totals.items()))


if __name__ == "__main__":
    main()

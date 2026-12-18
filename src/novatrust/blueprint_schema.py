"""Draft 2020-12 structural contract for synthetic enterprise inputs."""

from copy import deepcopy

from .contracts import BOOL, DAY, record

STRING = {"type": "string", "pattern": r"\S"}
ID = {"type": "string", "pattern": r"^[A-Z][A-Z0-9_-]*$"}
OPTIONAL_ID = {"anyOf": [ID, {"type": "null"}]}
COUNT = {"type": "integer", "minimum": 0}
POSITIVE = {"type": "integer", "minimum": 1}


def items(schema, size=None):
    result = {
        "type": "array",
        "items": schema,
        "uniqueItems": True,
        "minItems": size or 1,
    }
    if size:
        result["maxItems"] = size
    return result


def mapping(keys, values):
    return {
        "type": "object",
        "minProperties": 1,
        "propertyNames": keys,
        "additionalProperties": values,
    }


def counts(fields):
    return record(**{field: COUNT for field in fields.split()})


GOVERNANCE = record(
    board_id=ID,
    audit_committee_id=ID,
    board_membership=STRING,
    audit_functional_reporting=mapping(ID, ID),
    audit_administrative_reporting=mapping(ID, ID),
    second_line_lead=ID,
    risk_acceptance_authority=ID,
    risk_acceptance_constraint=STRING,
    first_line_departments=items(ID),
    second_line_departments=items(ID),
    third_line_departments=items(ID),
)

COMMERCIAL = record(
    version={"const": "1.0"},
    status=STRING,
    currency={"const": "USD"},
    period=STRING,
    legal_entity=record(
        id=ID,
        type=STRING,
        headquarters=STRING,
        operating_markets=items(STRING),
        prospective_markets=items(STRING),
        incorporation_state=STRING,
        license_status=STRING,
    ),
    segments=items(
        record(
            id=ID,
            name=STRING,
            accounts=POSITIVE,
            annual_eligible_volume_per_account_usd=COUNT,
            monthly_platform_fee_per_account_usd=COUNT,
            orchestration_fee_bps={**COUNT, "maximum": 10000},
        ),
    ),
    professional_services_annual_usd=COUNT,
    eligible_average_transaction_usd=POSITIVE,
    peak_to_mean_rate_assumption=POSITIVE,
    annual_operating_costs_usd=counts(
        "fully_loaded_personnel_including_sales_compensation "
        "cloud_and_third_party_technology nonpayroll_sales_and_marketing "
        "facilities_insurance_and_professional_services"
    ),
    economics_assumptions=items(STRING),
    business_services=items(record(id=ID, name=STRING, owner=ID, systems=items(ID))),
    customer_actors=items(
        record(
            actor_id=ID,
            relationship=STRING,
            segment=OPTIONAL_ID,
            included_in_active_accounts=BOOL,
        ),
    ),
    commitment_targets=record(
        api_monthly_availability_percent={
            "type": "number",
            "minimum": 0,
            "maximum": 100,
        },
        critical_service_rto_minutes=POSITIVE,
        critical_service_rpo_minutes=POSITIVE,
        status=STRING,
    ),
    payment_boundary=record(
        card_entry=STRING,
        orion_data=items(STRING),
        prohibited_intended_data=items(STRING),
        settlement=STRING,
        provider_responsibilities=items(STRING),
        orion_responsibilities=items(STRING),
        technical_owner=ID,
        business_owner=ID,
        contract_owner=ID,
        oversight_owner=ID,
    ),
    ai_scope=record(internal_assistant=STRING, risk_analytics=STRING),
    applicability_hypotheses=items(record(source=STRING, basis=STRING)),
)

GENERIC_BLUEPRINT = record(
    blueprint_version={"const": "1.2"},
    id=ID,
    synthetic={"const": True},
    assessment_date=DAY,
    seed=COUNT,
    domain={"type": "string", "pattern": r"^[a-z0-9-]+\.example$"},
    legacy_reference=STRING,
    enterprise=record(
        name=STRING,
        business=STRING,
        headquarters=STRING,
        work_model=STRING,
        payment_model=STRING,
        lanes=items({"enum": ["corporate_it", "production"]}, 2),
        active_employees=POSITIVE,
        departed_people=COUNT,
        value_chain=items(STRING),
        market=STRING,
    ),
    departments=items(
        record(
            id=ID,
            name=STRING,
            active_headcount=POSITIVE,
            accountable_person=ID,
            team_allocations=mapping(STRING, POSITIVE),
        ),
    ),
    anchor_people=items(
        record(
            id=ID,
            display_label=STRING,
            role=STRING,
            manager=OPTIONAL_ID,
            department=ID,
            active=BOOL,
        ),
    ),
    external_actors=items(record(id=ID, role=STRING)),
    systems=items(
        record(
            id=ID,
            name=STRING,
            owner=ID,
            lane={"enum": ["corporate_it", "production", "shared"]},
        ),
    ),
    reserved_legacy_accounts=items(record(id=ID, person=ID, privileged=BOOL)),
    identity_counts=counts(
        "employee_user guest_user departed_user admin_user service_user "
        "application_service_principal agent_associated_principal"
    ),
    endpoint_counts=counts(
        "windows_laptop macos_laptop ubuntu_laptop iphone ipad shared_spare"
    ),
    aws=record(
        primary_region=STRING,
        recovery_region=STRING,
        accounts=items(
            record(
                id=ID,
                name=STRING,
                ou={
                    "enum": [
                        "root",
                        "security",
                        "infrastructure",
                        "workloads",
                        "sandbox",
                    ]
                },
            ),
        ),
    ),
    github_repositories=items(record(id=ID, name=STRING)),
    control_target=POSITIVE,
    source_target=POSITIVE,
    reviewed_mapped_source_minimum=POSITIVE,
    scale_profiles=record(S1=POSITIVE, S2=POSITIVE, S3=POSITIVE),
    status=STRING,
    executive_ids=items(ID),
    governance=GOVERNANCE,
    anchor_team_assignments=mapping(ID, STRING),
    commercial_model=COMMERCIAL,
)
GENERIC_BLUEPRINT["$schema"] = "https://json-schema.org/draft/2020-12/schema"
GENERIC_BLUEPRINT["$id"] = "urn:novatrust:enterprise:generic:1.2"

# Retain the standalone S1 contract and its original schema identifier.
BLUEPRINT = deepcopy(GENERIC_BLUEPRINT)
BLUEPRINT["$id"] = "urn:novatrust:enterprise:1.2"


def exact_sizes(schema, **sizes):
    for name, size in sizes.items():
        schema["properties"][name].update(minItems=size, maxItems=size)


exact_sizes(
    BLUEPRINT,
    departments=12,
    anchor_people=16,
    systems=16,
    reserved_legacy_accounts=2,
    github_repositories=12,
    executive_ids=7,
)
exact_sizes(BLUEPRINT["properties"]["aws"], accounts=9)
exact_sizes(
    BLUEPRINT["properties"]["commercial_model"],
    segments=3,
    business_services=7,
    customer_actors=3,
)

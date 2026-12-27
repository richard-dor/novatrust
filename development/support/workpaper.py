"""Read-only workpapers for one proposed use of the Orion assistant."""

from dataclasses import dataclass
from datetime import date

from novatrust.blueprint import APPROVED, keyed, validate_blueprint
from novatrust.contracts import load

AS_OF = date(2026, 12, 25)
LEGAL_REVIEW = date(2026, 12, 26)
SYSTEM = "SYS008"
USE = "SYS008-DRAFT"
EDITION = "ISO/IEC 42001:2023"
RMF = "NIST AI 100-1 (2023)"
LAW = "https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng"
SOURCES = (
    ("Original Regulation 2024/1689 (historical)", LAW),
    ("Amending Regulation 2026/1744", "https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng"),
    ("Consolidation 27 July 2026 (navigation)",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02024R1689-20260727"),
)
DATES = (
    ("General application", "2 August 2026"),
    ("Article 50(2) transition for qualifying earlier generative systems", "2 December 2026"),
    ("Annex III, Article 6(2)", "2 December 2027"),
    ("Annex I, Article 6(1)", "2 August 2028"),
)


def _same_id(left, right):
    return (isinstance(left, str) and isinstance(right, str) and bool(left)
            and left.isprintable() and left == left.strip() and left == right)


def check_context(ticket_tenant, source_tenant):
    """Exercise a proposed case boundary without processing customer data."""
    if not _same_id(ticket_tenant, source_tenant):
        raise ValueError("unverified or cross-tenant context")


def check_case_context(ticket_tenant, source_tenant, ticket_case, source_case):
    """Reject unrelated case notes even when both tickets share a tenant."""
    check_context(ticket_tenant, source_tenant)
    if not _same_id(ticket_case, source_case):
        raise ValueError("unverified or cross-case context")


CLASS = "Internal drafting only. No high-risk use identified under the stated assumptions."


@dataclass(frozen=True)
class Review:
    number: int
    annex: str
    function: str
    control: str
    impact: str
    evidence: str
    treatment: str
    residual: str
    rationale: str
    system: str = SYSTEM
    edition: str = RMF
    status: str = "candidate"
    decision: str = "pending"


REVIEWS = (
    Review(1, "A.3.2", "GOVERN", "Assign a named human sender",
           "A rushed agent may relay an invented refund promise that costs a customer money.",
           "Named approval trail", "Require explicit sender review and route disputes to a supervisor.",
           "Agents can still rubber-stamp a draft.", "A named sender makes responsibility testable."),
    Review(2, "A.5.4", "MAP", "Examine access across language groups",
           "Poor translations may delay urgent help for non-native speakers.",
           "Language and accessibility impact review", "Offer direct human routing in each supported language.",
           "Small groups may be missed in sampling.", "Group-specific barriers change who may be harmed."),
    Review(3, "A.6.2.4", "MEASURE", "Check grounded replies before rollout",
           "A stale policy can give a customer the wrong deadline and prevent an appeal.",
           "Versioned replay results by language", "Compare policy citations and error rates against human answers.",
           "Coverage may degrade as policies change.", "Repeated examples expose incorrect and unequal answers."),
    Review(4, "A.7.2", "MANAGE", "Minimize ticket context",
           "A malicious ticket may induce disclosure of another person's case notes.",
           "Tenant isolation and redaction test", "Limit retrieval to the current case and stop drafting on mismatch.",
           "Free text may reveal identifiers.", "Scope limits reduce the consequence of malicious instructions."),
    Review(5, "A.5.5", "MAP", "Consider effects beyond a single ticket",
           "Repeated incorrect dispute guidance can erode public confidence in payment redress.",
           "Aggregate complaint trend review", "Escalate repeat failures and withdraw affected templates.",
           "Underreporting may hide systemic harm.", "Aggregate harm can be invisible in isolated tickets."),
)


def resolve_inventory(inventory=None):
    config = load(APPROVED) if inventory is None else inventory
    validate_blueprint(config)
    systems = keyed(config["systems"])
    owner = keyed(config["anchor_people"])
    service = systems[SYSTEM]
    repo = keyed(config["github_repositories"])["REPO005"]
    boundary = config["commercial_model"]["ai_scope"]["internal_assistant"]
    if service["owner"] != "P015" or not owner["P015"]["active"]:
        raise ValueError("reconcile support ownership")
    return config, service, owner, repo, boundary


def render(records=REVIEWS, *, classification=CLASS, as_of=AS_OF, inventory=None,
           sources=SOURCES, dates=DATES):
    config, service, owner, repo, boundary = resolve_inventory(inventory)
    if classification != CLASS or as_of != AS_OF or sources != SOURCES or dates != DATES:
        raise ValueError("classification needs new legal review")
    records = tuple(records)
    if any(not isinstance(r, Review) or type(r.number) is not int for r in records):
        raise ValueError("invalid review identifier")
    if tuple(r.number for r in records) != tuple(r.number for r in REVIEWS):
        raise ValueError("missing, duplicated or reordered review")
    lines = [
        f"# {USE} · proposed use · {as_of}", "", "## Inventory", "",
        f"{config['id']} / {SYSTEM} {service['name']} / {repo['id']} {repo['name']}",
        f"Accountable owner {service['owner']} · {owner[service['owner']]['role']}",
        f"Existing boundary — {boundary}.",
        "Orion staff use an internal model to draft policy answers. A human checks sources and sends or escalates.",
        "No payments, account changes or eligibility decisions are in scope.",
        "Assume Orion deploys a third-party system. Provider and model version are unverified.",
        "Inputs are a redacted ticket and approved policy extracts. No training reuse or tool execution.",
        "Design stage only. Reassess provider duties on rebranding, modification or change of purpose.",
        "", f"## EU screen · {LEGAL_REVIEW} · review required", "",
        *(f"- [{label}]({url})" for label, url in sources),
        "",
        "Assume EU staff use under Articles 2–3. Confirm placement date, provider and deployer roles,",
        "model version, retention and processing location before use. No operating evidence is available.",
        "Check AI literacy measures for support staff and the amended allocation of duties (Article 4).",
        "Screen for manipulation, exploitation, social scoring and biometric uses under Article 5.",
        "None is intended. Escalate any change in purpose, profiling or direct customer interaction.",
        "No regulated safety function, employment screening, credit evaluation or eligibility decision is intended.",
        classification,
        "Article 50(1) — check whether the provider must inform staff at first interaction or AI use is obvious.",
        "Article 50(2) — separately check the provider's machine-readable marking duties and exceptions.",
        "Human editing of private replies alone does not settle provider duties. Recheck public-interest publication.",
        "Articles 111 and 113 — check transition eligibility for systems placed on the market or put into",
        "service before 2 August 2026. Placement is unknown. Do not assume an exemption.",
        "Amended schedule below. The two Annex dates concern Chapter III sections 1–3 except Article 6(5).",
        *(f"- {event} — {day}" for event, day in dates),
        "Timing does not establish high-risk status. Counsel must verify subsequent changes before reliance.",
        "", f"## Selected {EDITION} Annex A gaps", "",
    ]
    impacts, mappings = [], []
    for r, source in zip(records, REVIEWS, strict=True):
        if r.system != SYSTEM:
            raise ValueError("inconsistent system")
        if r.edition != RMF or r.status != "candidate":
            raise ValueError("stale or unsupported mapping")
        if r.decision != "pending":
            raise ValueError("unapproved risk decision")
        if not r.evidence.strip() or r != source:
            raise ValueError("missing evidence request or changed scope")
        key = f"{USE}-{r.number:02}"
        trace = " / ".join(f"{USE}-{kind}{r.number:02}" for kind in "CREFT")
        lines.extend([f"### {r.annex} · {r.control}", "", trace, "",
                      f"Proposed applicable. {r.impact}",
                      f"UNKNOWN — missing {r.evidence}. Finding open. {r.treatment}", ""])
        impacts.extend([f"### {key} · {r.control}", "", trace, "", r.impact,
                        f"Residual risk pending owner review. {r.residual}", ""])
        mappings.extend([f"- {trace} · {r.annex} → {r.function} ({r.status}). {r.rationale}"])
    lines.extend(["## Impact review", "", *impacts, f"## Candidate direction to {RMF}", "",
                  "[Framework](https://doi.org/10.6028/NIST.AI.100-1)", "", *mappings])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(render(), end="")

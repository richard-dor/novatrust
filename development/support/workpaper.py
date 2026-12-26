"""Read-only workpapers for one proposed use of the Orion assistant."""

from dataclasses import dataclass
from datetime import date

from novatrust.blueprint import APPROVED, keyed, validate_blueprint
from novatrust.contracts import load

AS_OF = date(2026, 12, 25)
SYSTEM = "SYS008"
USE = "SYS008-DRAFT"
EDITION = "ISO/IEC 42001:2023"
RMF = "NIST AI 100-1 (2023)"
LAW = "https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng"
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


def render(records=REVIEWS, *, classification=CLASS, as_of=AS_OF, inventory=None):
    config, service, owner, repo, boundary = resolve_inventory(inventory)
    if classification != CLASS or as_of != AS_OF:
        raise ValueError("classification needs new legal review")
    if tuple(r.number for r in records) != tuple(r.number for r in REVIEWS):
        raise ValueError("missing, duplicated or reordered review")
    lines = [
        f"# {USE} · proposed use · {as_of}", "", "## Inventory", "",
        f"{config['id']} / {SYSTEM} {service['name']} / {repo['id']} {repo['name']}",
        f"Accountable owner {service['owner']} · {owner[service['owner']]['role']}",
        f"Existing boundary — {boundary}.",
        "Orion staff use an internal model to draft policy answers. A human checks sources and sends or escalates.",
        "Assume Orion deploys a third-party system. Provider and model version are unverified.",
        "Inputs are a redacted ticket and approved policy extracts. No training reuse or tool execution.",
        "Design stage only. Reassess provider duties on rebranding, modification or change of purpose.",
        "", "## Legal screen · original act, pending counsel", "",
        f"[Regulation (EU) 2024/1689]({LAW}), Official Journal 12 July 2024.",
        "Assume EU deployment under Article 2 and an AI system under Article 3.",
        "No manipulation, sensitive biometric processing, social scoring or exploitation is intended (Article 5).",
        "No regulated product safety function or Annex III decision on employment, credit or essential access (Article 6).",
        classification,
        "The agent interacts with AI. Check provider notice to staff at first interaction and whether use is obvious.",
        "Review synthetic text marking separately. Customers receive human-reviewed private replies, not public-interest publications.",
        "Direct customer chat, profiling or autonomous eligibility decisions require a fresh screen before use.",
        "Original Article 113 schedule — literacy and prohibitions from 2 February 2025, Article 50 and general application",
        "from 2 August 2026, Article 6(1) and related obligations from 2 August 2027. Verify amendments before reliance.",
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

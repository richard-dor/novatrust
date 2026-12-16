# BIP-BOOT-06 — MVP specification

**Revision:** 1.1 · **Status:** Accepted, as amended · **Date:** 2026-12-15 · **Authority:** Maintainer

> [!IMPORTANT]
> M01–M14 in v0.1.0, ten initial controls and one Prowler adapter. All documented initial acceptance criteria and integrated release gates must pass or be expressly amended. No fixed engineering ceiling. See [BIP-AMD-01](BIP-AMD-01-outcome-based-release.md) and [BIP-AMD-02](BIP-AMD-02-documentation-architecture.md).

![architecture diagram](../assets/diagrams/architecture.svg)

[Editable diagram source](../assets/diagrams/architecture.dot). Target design, not verified implementation.

## Original decision record — historical

<details>
<summary>Expand original record; superseded proposals and time limits are historical only</summary>

**Status:** Accepted
**Date:** 2026-12-11

## Context and objective
NovaTrust is a public, MIT-licensed (eligible original materials), modular enterprise assurance system maintained through GRC Engineering Commons. Orion Dynamics is its synthetic fintech reference enterprise. Operation: Customer Trust supplies the initial connected scenario. Design for thirty progressively disclosed capabilities; implement thin coverage of the ten known requirements in one system, not ten independent applications. Maximum bootstrap and MVP effort: six hours across two focused sessions.

## Accepted capability acceptance matrix
| ID | Capability | Minimum artifact or behavior | Depth |
|---|---|---|---|
| M01 | ITGC testing | Ten test definitions; execute shared checks; record results | Executable |
| M02 | SOC 2 foundation | One-page scope/readiness memo linked to control IDs | Documentation |
| M03 | Access review | Reconcile synthetic HR/access records; report departed user and unapproved privilege | Executable |
| M04 | PBC tracker | Generate evidence-request/status table from shared results; include missing evidence | Generated |
| M05 | Risk register | Five risks linked to obligations, assets and controls | Data |
| M06 | Cyber risk memo | Short underwriting-style memo using scenario findings and explicit limitations | Documentation |
| M07 | PCI/SOC 2 overlap | Payment data flow, provisional scope and selected mappings; no validated SAQ claim | Documentation |
| M08 | Contract terms | Three original sample clauses with approval/negotiation positions and control links | Data |
| M09 | Cloud monitoring | Repeatable synthetic configuration checks; Prowler structured output adapter | Executable |
| M10 | Control catalog | Ten JSON controls, schema validation, CI and generated readable catalog | Executable |

Coverage is partial and does not satisfy all original assignments. M06 does not perform the original public-company SEC filing analysis. M09 does not demonstrate two weeks of live scheduled monitoring.

## Accepted external integration
Accepted: Prowler structured JSON-OCSF output adapter. Consume a small, independently generated, clearly labeled synthetic fixture conforming to the supported output contract; verify against official version-specific documentation or actual authorized output, and normalize into NovaTrust results. A fixture-based compatibility adapter is not a live scanner integration. Alternatives considered but deferred: Conftest executable policy evaluation and OSCAL artifact validation. Only one specialized integration is targeted. Verify tool version, license, input contract and failure handling. If verification is not achievable in the timebox, report the integration as incomplete.

## Accepted architecture and scope
Python 3.12+, JSON, jsonschema, unittest, GitHub Actions, Markdown; explicit module registry, shared stable IDs, versioned result envelope; no dynamic plugin framework. Expanded scenario registry with minimum representatives of Finance, Legal, HR and Product Engineering in addition to accepted core personas. No real identities or customer data. Unknown capabilities remain unallocated beyond a roadmap; do not invent contracts for them.

## Acceptance gates
- Clean clone: documented install and one command to execute the scenario without credentials.
- All ten capability IDs have traceable artifacts and explicit coverage limitations.
- Ten controls yield reproducible PASS, FAIL and UNKNOWN outcomes; unavailable or invalid evidence cannot yield PASS.
- At least one deliberate failure is fixed and reevaluated; automated tests exercise negative paths and broken references.
- Result records identify module, control, subject, source, timestamp and evidence references; hashes where useful, without claiming tamper-proof storage.
- One specialized adapter passes valid and malformed-input tests; verify actual compatibility, state fixture/live distinction.
- CI validates schemas and tests; README documents architecture, run instructions, limitations and attribution.
- Public release review covers secrets, confidentiality, third-party rights and licensing. Generic replaceable fixtures remain available; character-inspired data subject to accepted publication policy.

## Non-goals
No UI, database, paid cloud resources, agentic runtime, full OSCAL conformance, live production scanning, full original assignment completion, production assurance claims or certification completion.

## Timebox
Six hours total including bootstrap; account for elapsed active work before allocation. Proposed remaining-work allocation: 40% core and fixtures, 20% adapter, 20% tests and CI, 20% documentation and release review. Cut optional depth and report any unmet acceptance criteria; no silent expansion.

## Open decisions
Timebox remaining, exact Prowler version and format verification, name/IP clearance and dependency license review. No code has been implemented or tested.

## Acceptance and amendments
Accepted 2026-12-11: all ten known capabilities with selectively deep implementation; Prowler structured output adapter; ten initial controls (increased from five). All other proposed scope, non-goals, repository structure and six-hour total timebox retained. No further modifications. The original five control objectives remain; the five additional objectives will be selected during implementation to support the known requirements. This does not authorize additional time. The repository structure proposed in Gate 06 remains the target, instantiated only as needed.

</details>

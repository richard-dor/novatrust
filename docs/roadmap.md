# NovaTrust — Capability roadmap

**Revision:** 1.2 · 2026-12-20 · Intake reconciliation; M01–M14 release scope unchanged. See [NVT-5 evidence](engineering/nvt-5.md) for current implementation and verification.

[AMD-03](decisions/BIP-AMD-03-enterprise-simulation-and-assurance-at-scale.md) introduces the [S1 configuration foundation](architecture/enterprise-blueprint.md)
before Wave 2. The [public catalog](capabilities/README.md) records current
delivery depth. The original GHM assignments and release gates remain separate.

Historical scope diagram (December 15 baseline; excludes subsequent backlog intake):

![Scope map](assets/diagrams/capabilities.svg)

| ID | Capability | Initial artifact / behavior | Depth | State |
|---|---|---|---|---|
| M01 | ITGC testing | Ten test definitions; shared checks; results | Executable | Accepted synthetic MVP |
| M02 | SOC 2 foundation | Scope/readiness memo linked to controls | Documentation | Accepted synthetic MVP |
| M03 | Access review | Synthetic HR/access reconciliation; departed and unapproved privilege | Executable | Accepted synthetic MVP |
| M04 | PBC tracker | Generate evidence register including missing | Generated | Accepted synthetic MVP |
| M05 | Risk register | Five risks linked to obligations, assets and controls | Data | Accepted synthetic MVP |
| M06 | Cyber risk memo | Synthetic underwriting-style memo; no SEC analysis | Documentation | Scoped; unverified |
| M07 | PCI/SOC 2 overlap | Payment flow, provisional scope and mappings; no validated SAQ | Documentation | Scoped; unverified |
| M08 | Contract terms | Three original clauses, approvals and links | Data | Scoped; unverified |
| M09 | Cloud monitoring | Synthetic checks and Prowler adapter; no live two-week monitoring | Executable | Scoped; unverified |
| M10 | Control catalog | Ten JSON controls, schema, CI and readable catalog | Executable | Scoped; unverified |
| M11 | Common control framework | Map existing ten controls across applicable frameworks; deduplication | Proposed initial mapping | Scoped; unverified |
| M12 | Policy-as-code | One preventive check, owner/expiry exception; blocked/valid/expired tests | Proposed initial executable | Scoped; unverified |
| M13 | Compliance data engineering | Normalize synthetic sources and demonstrate one joined check | Proposed initial executable | Scoped; unverified |
| M14 | Evidence trust | Spec, model and transparent ranking of 20 synthetic evidence items | Proposed initial executable | Scoped; unverified |
| M15 | Unified audit evidence requests | Reviewed evidence reuse by scope, period, owner and freshness; measured reduction and lineage | Proposed | Backlog; not authorized for implementation |
| M16 | Continuous monitoring and remediation | Two synthetic runs; inventory, findings, policy deadlines and verified closure | Proposed | Backlog; not authorized for implementation |
| M17 | Grounded customer assurance responses | 50 original questions independently graded; citations, abstention and human approval | Proposed | Backlog; not authorized for implementation |
| M18 | Evidence collection orchestration | Five recurring synthetic tasks; idempotency, logs and failure visibility | Proposed | Backlog; not authorized for implementation |
| M19 | Continuous change management assurance | Complete population, independent approval, direct pushes, emergency review, audit evidence and seeded oracle | Proposed | Backlog; not authorized for implementation |
| M20 | Awaiting requirement | TBD | TBD | Unknown |
| M21 | Awaiting requirement | TBD | TBD | Unknown |
| M22 | Awaiting requirement | TBD | TBD | Unknown |
| M23 | Awaiting requirement | TBD | TBD | Unknown |
| M24 | Awaiting requirement | TBD | TBD | Unknown |
| M25 | Awaiting requirement | TBD | TBD | Unknown |
| M26 | Awaiting requirement | TBD | TBD | Unknown |
| M27 | Awaiting requirement | TBD | TBD | Unknown |
| M28 | Awaiting requirement | TBD | TBD | Unknown |
| M29 | Awaiting requirement | TBD | TBD | Unknown |
| M30 | Awaiting requirement | TBD | TBD | Unknown |

Original assignments are not all fully covered. M11–M14 initial depths are proposals retained in the current execution baseline; original targets remain in the [intake](product/GHM-11-14-intake.md). Lifecycle: unknown → scoped → designed → implemented → tested → released.

See [future capability extension map](architecture/future-capability-extension-map.md) for candidate attachment zones. No module IDs are preassigned.

M15–M19: [intake and proposed acceptance criteria](product/GHM-15-19-intake.md). M20–M30 remain undisclosed. Candidate attachments are not accepted architecture changes.

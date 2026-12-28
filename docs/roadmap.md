# NovaTrust — Capability roadmap

**Revision:** 1.7 · 2026-12-28 · M01–M14 remain the initial release scope. All fourteen have [synthetic MVP acceptance](capabilities/verification.md). Formal release remains on hold. See [NVT-5 evidence](engineering/nvt-5.md) for current implementation and verification.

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
| M06 | Cyber risk memo | Synthetic underwriting-style memo; no SEC analysis | Documentation | Accepted synthetic MVP |
| M07 | PCI/SOC 2 overlap | Payment flow, provisional scope and mappings; no validated SAQ | Documentation | Accepted synthetic MVP |
| M08 | Contract terms | Three original clauses, approvals and links | Data | Accepted synthetic MVP |
| M09 | Cloud monitoring | Synthetic checks and Prowler adapter; no live two-week monitoring | Executable | Accepted synthetic MVP |
| M10 | Control catalog | Ten JSON controls, schema, CI and readable catalog | Executable | Accepted synthetic MVP |
| M11 | Common control framework | OCCF design, with individual control reviews tracked separately | Spreadsheet | Accepted synthetic MVP |
| M12 | Policy-as-code | One preventive check, owner/expiry exception; blocked/valid/expired tests | Synthetic executable | Accepted synthetic MVP |
| M13 | Compliance data engineering | Normalize synthetic sources and demonstrate one joined check | Synthetic executable | Accepted synthetic MVP |
| M14 | Evidence trust | Spec, model and transparent ranking of 20 synthetic evidence items | Synthetic executable | Accepted synthetic MVP |
| M15 | Unified audit evidence requests | Reviewed evidence reuse by scope, period, owner and freshness; measured reduction and lineage | Extended development | Scoped |
| M16 | Continuous monitoring and remediation | Two synthetic runs; inventory, findings, policy deadlines and verified closure | Extended development | Scoped |
| M17 | Grounded customer assurance responses | 50 original questions independently graded; citations, abstention and human approval | Extended development | Scoped |
| M18 | Evidence collection orchestration | Five recurring synthetic tasks; idempotency, logs and failure visibility | Extended development | Scoped |
| M19 | Continuous change management assurance | Complete population, independent approval, direct pushes, emergency review, audit evidence and seeded oracle | Extended development | Scoped |
| M20 | SSP and enclave configuration reconciliation | Eight access and audit commitments, observed settings and proposed revision | Extended development | Scoped |
| M21 | Configuration reassessment and remediation tracking | Comparable baseline and retest, residual work and evidence-backed closure | Extended development | Scoped |
| M22 | Machine-readable system security plan | Fifteen applicable Moderate controls with a matching readable plan | Extended development | Scoped |
| M23 | Defense subcontract assurance | Clause register, evidence-based scoring and corrective actions | Extended development | Scoped |
| M24 | AI management system assurance | Support assistant inventory, impact review and control gaps | Extended development | Scoped |
| M25 | Local agent governance | [MCP demo](../development/agent/demo.py) with scoped tools, human approval and failure isolation | Extended development | Implemented |
| M26 | Awaiting requirement | TBD | TBD | Unknown |
| M27 | Awaiting requirement | TBD | TBD | Unknown |
| M28 | Awaiting requirement | TBD | TBD | Unknown |
| M29 | Awaiting requirement | TBD | TBD | Unknown |
| M30 | Awaiting requirement | TBD | TBD | Unknown |

Original assignments are not all fully covered. M11–M14 initial depths are proposals retained in the current execution baseline; original targets remain in the [intake](product/GHM-11-14-intake.md). Lifecycle: unknown → scoped → designed → implemented → tested → released.

See [future capability extension map](architecture/future-capability-extension-map.md) for candidate attachment zones. M26–M30 remain undisclosed.

See the [M15–M19 intake](product/GHM-15-19-intake.md) and [M20–M21 intake](product/GHM-20-21-intake.md). Candidate dependencies require separate architecture review.

# NovaTrust — Capability roadmap

**Revision:** 1.8 · 2026-12-28 · M01–M14 remain the initial release scope. All fourteen have [synthetic MVP acceptance](capabilities/verification.md). The [Community Preview](https://github.com/richard-dor/novatrust/releases/tag/v0.1.0-preview.2) is a pre-release. Full release and scale approval remain separate. See [NVT-5 evidence](engineering/nvt-5.md) for current implementation and verification.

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
| M26 | AI vendor assessment and scoring rubric | Compare three equivalent offerings for Orion’s support drafting use case using evidence and documented scoring rules | Extended development | Scoped |
| M27 | AI-assisted System Security Plan (SSP) review | [Measure agreement with independent human review](#m27-review-design) across 30 statements and define when a reviewer must intervene | Extended development | Scoped |
| M28 | Awaiting requirement | TBD | TBD | Unknown |
| M29 | Awaiting requirement | TBD | TBD | Unknown |
| M30 | Awaiting requirement | TBD | TBD | Unknown |

Original assignments are not all fully covered. M11–M14 initial depths are proposals retained in the current execution baseline; original targets remain in the [intake](product/GHM-11-14-intake.md). Lifecycle: unknown → scoped → designed → implemented → tested → released.

See [future capability extension map](architecture/future-capability-extension-map.md) for candidate attachment zones. M28–M30 await requirements.

See the [M15–M19 intake](product/GHM-15-19-intake.md) and [M20–M21 intake](product/GHM-20-21-intake.md). Candidate dependencies require separate architecture review.

## M27 review design

Get Hired Month project 27 draws on the Cybersecurity Engineer, GRC with AI role at Assurity Trusted Solutions. This is a roadmap entry only. The Community Preview still covers M01–M14.

- **M22 provides the plan structure.** Use its control identifiers and plan fields to trace 30 ambiguous synthetic or public statements to controls. Several statements may refer to the same control.
- **M24 guides human oversight.** Establish the evaluation rubric, reviewer responsibilities and escalation criteria before comparing outputs.
- **M26 informs model selection.** Check the provider’s data handling, retention and permitted use before sending any material to a hosted model. The support drafting assessment does not authorize this separate use case.

For each statement, record an independent human assessment before revealing the model’s proposed testable control and expected evidence. Compare the two against the rubric. Report agreement as a count and percentage, explain disagreements and document which cases always require a human. Agreement alone does not establish correctness.

# NovaTrust capability catalog

Choose a task below. Wave 1 kits include synthetic Orion Dynamics examples
that open directly on GitHub. [Run the scenario](../../README.md) to reproduce
them. [Verification and assignment boundaries](verification.md) describe the
evidence behind each state.

**Scoped** means requirements only. **Partially implemented** means a subset
exists. **Implemented** means the stated artifact is available. **Tested** adds
repeatable checks for the stated depth. **Accepted** requires a recorded
maintainer decision. [Wave 1 review](https://github.com/richard-dor/novatrust/pull/3)
accepted M01–M05 at synthetic MVP depth. M06–M14 remain pending. Unknown IDs have
no assigned requirement. M15–M21 are scoped for extended development only.
The initial release remains M01–M14. Proposals and passing tests alone do not establish acceptance.

ID | Capability | Available depth | Delivery | Acceptance
---|---|---|---|---
M01 | [ITGC Testing Kit](M01.md) | Ten tests and [workbook](samples/workbook.md) | Tested | Accepted synthetic MVP
M02 | [SOC 2 Readiness Kit](M02.md) | Scope, baseline policies, briefing and [register](samples/requests.md) | Implemented | Accepted synthetic MVP
M03 | [Access Review Automation](M03.md) | Two accounts and [retest](samples/access.md) | Tested | Accepted synthetic MVP
M04 | [PBC Evidence Management](M04.md) | [Requests](samples/requests.md) and stale evidence drill | Tested | Accepted synthetic MVP
M05 | [Enterprise Risk Register](M05.md) | Five [risk assessments](samples/risks.md) with tested joins | Tested | Accepted synthetic MVP
M06 | [Cyber risk memo](../engineering/nvt-5.md) | Synthetic underwriting view | Implemented | Pending
M07 | [PCI and SOC 2 overlap](../engineering/nvt-5.md) | Provisional payment flow | Implemented | Pending
M08 | [Contract terms](../../src/novatrust/data/catalog.json) | Three sample clauses | Implemented | Pending
M09 | [Cloud monitoring](../engineering/nvt-5.md) | Synthetic checks and narrow scanner projection | Partially implemented | Pending
M10 | [Control catalog](../../src/novatrust/data/catalog.json) | Ten validated controls | Tested | Pending
M11 | [Common control framework](../../src/novatrust/data/catalog.json) | Candidate mappings for ten controls | Partially implemented | Pending
M12 | [Policy as code](../../src/novatrust/core.py) | Storage proposal and exception decisions | Tested | Pending
M13 | [Compliance data engineering](../../src/novatrust/core.py) | HR and access join | Tested | Pending
M14 | [Evidence trust](../engineering/nvt-5.md) | Ranking of 20 slots | Tested | Pending
M15 | [Unified audit evidence requests](../product/GHM-15-19-intake.md) | Extended development | Scoped | Pending
M16 | [Continuous monitoring and remediation](../product/GHM-15-19-intake.md) | Extended development | Scoped | Pending
M17 | [Grounded customer assurance responses](../product/GHM-15-19-intake.md) | Extended development | Scoped | Pending
M18 | [Evidence collection orchestration](../product/GHM-15-19-intake.md) | Extended development | Scoped | Pending
M19 | [Continuous change management assurance](../product/GHM-15-19-intake.md) | Extended development | Scoped | Pending
M20 | [SSP and enclave configuration reconciliation](../product/GHM-20-21-intake.md) | Extended development | Scoped | Pending
M21 | [Configuration reassessment and remediation tracking](../product/GHM-20-21-intake.md) | Extended development | Scoped | Pending
M22 | — | — | Unknown | —
M23 | — | — | Unknown | —
M24 | — | — | Unknown | —
M25 | — | — | Unknown | —
M26 | — | — | Unknown | —
M27 | — | — | Unknown | —
M28 | — | — | Unknown | —
M29 | — | — | Unknown | —
M30 | — | — | Unknown | —

[Roadmap](../roadmap.md) · [Release criteria](../engineering/evaluation-and-release.md) · [Project home](../../README.md)

# BIP-BOOT-05 — Solution-space discovery

**Revision:** 1.1 · **Status:** Accepted, as amended · **Date:** 2026-12-15 · **Authority:** Maintainer

> [!IMPORTANT]
> Build core, adopt commodity, integrate Prowler structured output. Python 3.12+, JSON Schema, unittest, GitHub Actions. No dynamic plugins or new external tool integration authorized. Outcome-based gate supersedes timebox. See [BIP-AMD-01](BIP-AMD-01-outcome-based-release.md) and [BIP-AMD-02](BIP-AMD-02-documentation-architecture.md).

![strategy diagram](../assets/diagrams/strategy.svg)

[Editable diagram source](../assets/diagrams/strategy.dot). Target design, not verified implementation.

## Original decision record — historical

<details>
<summary>Expand original record; superseded proposals and time limits are historical only</summary>

**Status:** Accepted — 2026-12-11  
**Date:** 2026-12-11

## Context
NovaTrust is one modular, open-source enterprise assurance system targeting thirty progressively disclosed capabilities. Ten are known. Optimize time to a reproducible public MVP within two focused sessions (six hours maximum including bootstrap); avoid speculative infrastructure.

## Discovery and alternatives
- Build everything: maximum control but duplicates mature scanners, policy engines and validators; reject.
- Adopt an existing platform wholesale: potentially faster for operational compliance but may obscure the educational integration and portability objectives; not selected for this MVP.
- Build thin orchestration and integrate established components: recommended. No exhaustive market survey or runtime benchmark has been performed.

## Proposed disposition
| Capability | Decision | Rationale |
|---|---|---|
| Shared entity identifiers, references, module contracts, result envelope | Build | Distinctive integration and learning value |
| JSON Schema validation | Adopt python-jsonschema | Existing validator; do not write one |
| Tests | Adopt Python unittest initially | Standard library; minimal dependencies |
| Identity reconciliation and sample cloud checks | Build small deterministic fixture-based functions | Demonstrate mechanics; no production scanner claims |
| Live cloud scanning | Integrate Prowler later | Mature scanner with structured outputs; no live credentials required for MVP |
| Policy evaluation | Python functions now; consider OPA/Conftest later | Avoid premature DSL/runtime dependency |
| Control/assessment exchange | Reference OSCAL; defer native integration | Preserve stable IDs and mappings; no claim of OSCAL conformance |
| Evidence and reports | Build simple JSON/Markdown outputs | Provenance and traceability, no dashboard/database |
| CI | Adopt GitHub Actions | Run validation and tests on PRs |

## Architecture guardrails
Modular monolith, explicit module registration, no dynamic plugin discovery. Modules share versioned input/output contracts and stable identifiers; distinguish missing evidence from failure. Synthetic evidence only initially. Documentation and data capabilities need not be executable plugins. Do not invent interfaces for unknown requirements. Review third-party licenses before inclusion. No secrets or real customer data.

## Sources reviewed
- https://github.com/prowler-cloud/prowler/blob/master/README.md?plain=1 (Apache-2.0 scanner and structured output)
- https://www.openpolicyagent.org/docs/policy-testing
- https://www.conftest.dev/documentation/
- https://pages.nist.gov/OSCAL/learn/concepts/layer/
- https://python-jsonschema.readthedocs.io/en/stable/

## Open items
No components installed, benchmarked or integrated; existing repository reuse and dependency license verification remain outstanding. Actual MVP acceptance tests and scope will be fixed at Gate 06. Name/IP clearance remains outstanding. Decision accepted by maintainer; integration implementation and verification remain pending.

## Accepted decision and amendment
The maintainer accepts the build-core/adopt-commodity/integrate-specialized strategy, modular monolith with explicit module contracts, and proposed technology stack without modification. One specialized external tool integration must be attempted within the existing six-hour MVP timebox. Gate 06 selects the tool and acceptance criteria. The earlier deferred-integration baseline is amended only for that selected tool; other integrations remain deferred. No live cloud credentials are required. If the integration cannot be completed within the timebox, document the gap and do not claim completion.

## Consequences
A real adapter will demonstrate interoperability alongside the shared internal contracts. Dependency licensing, version compatibility, provenance and failure handling must be verified before publication. No implementation or external integration has yet been tested.

</details>

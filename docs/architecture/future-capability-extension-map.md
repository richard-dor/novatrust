# Future capability extension map — M15–M30

**State:** Target extension design · v1.2 · 2026-12-15

![Future capability attachment zones](../assets/diagrams/future-capability-zones.svg)

[Editable source](../assets/diagrams/future-capability-zones.dot).

The diagram records the December 15 baseline. The [current roadmap](../roadmap.md) scopes M15–M24 for extended development and reserves M25–M30 for future intake. Dashed edges indicate candidate attachment, not established module dependencies or implemented extension APIs. A new requirement may span multiple zones; no numbered ranges are reserved for any zone.

| Candidate zone | Current anchors | Contract to refine only when justified |
|---|---|---|
| Business context and obligations | M02, M05, M07, M08 | Obligations, risks, scope, commitments |
| Control governance | M10, M11 | Stable control IDs and mappings |
| Source ingestion | M03, M09, M13 | Source identity, schema/version, normalization |
| Evaluation and enforcement | M01, M12 | Assertions, policy decisions, exceptions, result envelope |
| Evidence and intelligence | M04, M06, M14 | Evidence provenance, trust and findings |
| Customer outcomes | M06 and customer response | Traceable outputs and consumer requirements |
| Cross-cutting services | Shared core | Explicit contracts; add orchestration, UI or services only if required and approved |

Intake: capture original requirement → identify beneficiary and outcome → map candidate anchors → design minimal contract → implement and verify → update roadmap and diagrams. No speculative plugins, directories, or issues for unknown requirements. See [current logical architecture](logical-architecture.md) and [roadmap](../roadmap.md).

# NovaTrust execution plan — proposed 2026-12-15

> Objective: deliver one reproducible public assurance system, not thirty applications. Current v0.1.0: M01–M14, ten controls, Prowler structured output adapter. All execution statuses must be reconciled against actual repository evidence.

![Outcome-based delivery sequence](../assets/diagrams/release.svg)

## Delivery sequence

```mermaid
flowchart TD
 A[Reconcile state, effort and blockers] --> B[Local repository baseline]
 B --> C[Shared contracts and synthetic fixtures]
 C --> D[Fourteen-capability connected workflow and ten controls]
 D --> E[Prowler output adapter]
 E --> F[Negative tests and CI]
 F --> G[Publication review and approval]
 G --> H[Verified release]
 H --> I[Evidence-led community posts]
```

| Work package | Exit criterion | Dependency |
|---|---|---|
| WP01 Reconciliation | Confirm actual implementation state, effort, blockers and next outcome | None |
| WP02 Foundation | Local repo, contracts, registry, fixture schema and stable IDs | WP01 |
| WP03 MVP | Ten controls, all fourteen capability artifacts and linked outputs | WP02 |
| WP04 Integration | Version-specific Prowler format and valid/invalid fixture tests | WP02 |
| WP05 Verification | Clean install, PASS/FAIL/UNKNOWN, remediation, CI and coverage limitations | WP03, WP04 |
| WP06 Release | Sanitization, rights/licensing review, approved remote actions, verified settings | WP05 |
| WP07 Community | Evidence-backed intro and technical posts | Verified evidence; repository link only when public |

Outcome-based release under BIP-AMD-01. Track actual effort and blockers. Required gates must pass or be expressly amended.

## Execution workflow
Team-managed Kanban: To Do → In Progress → In Review → Done. Blocked flag rather than a separate status; proposed operating rule: one engineering item in progress (not enforced). Done requires evidence and applicable acceptance criteria. Use existing statuses if already configured; do not recreate board or duplicate issues. M11–M14 are included in v0.1.0. Track M15–M21 separately from release work. Keep unknown M22–M30 on the roadmap only.

## Publication boundary
Community coordination remains in the operational knowledge base; no automatic posting. Public artifacts require verified evidence and approval.

# Security and trust boundaries

**State:** Proposed threat/control view · v1.1

![Untrusted input and evidence flow](../assets/diagrams/data-flow.svg)

| Boundary | Threat / failure | Required defensive behavior | Validation |
|---|---|---|---|
| Source → parser | Malformed, stale or unsupported input | Schema/version validation; explicit missingness | Invalid/absent fixture cannot PASS |
| Registry → evaluator | Broken or substituted references | Stable IDs and referential checks | Negative reference test |
| Evidence → reviewer | Misleading trust scores or provenance | Record source/time/subject; separate result and score | Rank sample evidence; test missing fields |
| Change → CI | Unsafe configuration, expired exception | Deterministic gate; owner and expiry | Blocked/valid/expired cases |
| Local → public repo | Secrets, proprietary material, rights risk | Staged/history review, generic alternatives, authorization | Publication review record |
| Untrusted PR → CI | Privileged execution | Read-only permissions, no secrets, pinned dependencies/actions | Inspect actual workflow |

Synthetic data only; no production scans, actual adversary activity or credentials. This is a design-level threat/control matrix, not a completed threat assessment. See [release criteria](../engineering/evaluation-and-release.md).

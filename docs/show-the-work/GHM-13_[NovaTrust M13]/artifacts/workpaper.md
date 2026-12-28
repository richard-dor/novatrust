# Cross-system access reconciliation

**Decision.** Investigate the administrator overlap before relying on separation of duties. The 15 December 2026 [reconciliation](joins.json) records a successful source manifest check. Six grants produced 24 applicable checks, with 16 passes, five failures and three unknowns. One grant can produce several findings.

## Trace each grant

A provider, asset and account identify a grant. A directory subject links it to a workforce record. Grouping by person reveals access that different login names can conceal.

| Grant | Subject | Person | Admin | Checks requiring action |
| --- | --- | --- | --- | --- |
| aws / APP / A1 | U4 | P005 | Yes | separate admins FAIL |
| aws / APP / A2 | U3 | P007 | No | None |
| aws / REPORTS / A3 | U9 | Unresolved | No | owner resolves FAIL, employed UNKNOWN, directory enabled UNKNOWN |
| github / APP / A1 | U1 | P005 | Yes | separate admins FAIL |
| github / APP / A2 | U2 | P012 | No | employed FAIL, directory enabled FAIL |
| github / DOCS / A3 | U3 | P007 | Yes | admin mfa UNKNOWN |

## Resolve exceptions

- **P005.** U1 and U4 point to the same person. Have independent owners compare both administrative roles and remove the conflict or document compensating oversight.
- **U2.** Verify the departure date and revoke any residual access. Obtain fresh exports from the directory and affected system.
- **U9.** Establish ownership before drawing a conclusion about employment. Preserve unknown results until the missing link is resolved.
- **U3.** Obtain current multifactor authentication evidence for the administrative grant. A separate ordinary grant cannot establish that privileged access is protected.

Retain the four source digests with the review. Reconcile any changed export against its own collection time before comparing results across systems. No grant was altered.

[Return to M13](../README.md)

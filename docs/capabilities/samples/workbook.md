# M01 · ITGC testing workbook · Synthetic Orion Dynamics

[Download CSV](workbook.csv) · [Catalog](../README.md)

| Control | Objective | Asset | Manual procedure | Request | Evidence | Baseline | After A01 fix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CTL01 | Disable departed accounts | SYS002 | Match account to HR ID and verify disabled status for leavers | HR departure list and directory export | E11 | FAIL | PASS |
| CTL02 | Approve privileged accounts | SYS002 | Compare grantee and role to an authorized approval before grant | Privilege grant and approval ticket | E12 | FAIL | FAIL |
| CTL03 | Encrypt evidence at rest | SYS004 | Inspect at-rest encryption for the evidence store | Storage encryption settings | E13 | PASS | PASS |
| CTL04 | Block public evidence access | SYS004 | Check that anonymous reads and public grants are blocked | Effective storage access policy | E14 | FAIL | FAIL |
| CTL05 | Enable cloud audit logging | SYS003 | Verify audit event capture is enabled for the environment | Cloud trail configuration | E15 | PASS | PASS |
| CTL06 | Require privileged MFA | SYS002 | Check that privileged users cannot sign in with a password alone | Privileged sign-in policy | E16 | PASS | PASS |
| CTL07 | Require TLS to processor | SYS001 | Verify the payment client requires TLS to the processor | Processor endpoint configuration | E17 | PASS | PASS |
| CTL08 | Review processor assurance | SYS005 | Check the assessment names this provider and records a completed review | Processor assurance review record | E18 | PASS | PASS |
| CTL09 | Test payment restoration | SYS001 | Trace a backup to a successful payment application restore test | Restore drill log | E19 | PASS | PASS |
| CTL10 | Retain audit history | SYS003 | Compare oldest available event against the agreed retention period | Retention settings and dated log sample | E20 | UNKNOWN | UNKNOWN |

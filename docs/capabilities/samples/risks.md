# M05 · Risk register with illustrative ratings · Synthetic Orion Dynamics

[Download CSV](risks.csv) · [Catalog](../README.md)

| Risk | Exposure | Scenario and consequence | Assets | Clause | Owner | Inherent | Baseline findings | Residual | Proposed mitigation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Unauthorized workforce access | A leaver or unapproved administrator could change payment access | SYS002 | O1 | P007 | 5 x 4 = 20 | CTL01 FAIL (E11), CTL02 FAIL (E12), CTL06 PASS (E16) | 4 x 4 = 16 | Revoke stale access and recertify privilege before onboarding |
| R2 | Evidence exposure | Public reads could expose evidence through an authorized decryption path | SYS004 | O2 | P003 | 4 x 5 = 20 | CTL03 PASS (E13), CTL04 FAIL (E14) | 4 x 5 = 20 | Block public access immediately and verify effective permissions |
| R3 | Undetected activity | Short retention could prevent investigation of unauthorized changes | SYS003 | O3 | P004 | 4 x 4 = 16 | CTL05 PASS (E15), CTL10 UNKNOWN (E20) | 3 x 4 = 12 | Agree a retention window with Legal and retrieve the oldest event |
| R4 | Processor compromise | A compromised processor could return fraudulent payment notifications | SYS001, SYS005 | O2 | P002 | 3 x 5 = 15 | CTL07 PASS (E17), CTL08 PASS (E18) | 2 x 5 = 10 | Verify callback authentication and obtain incident notification terms |
| R5 | Payment outage | A failed recovery could interrupt customer settlements | SYS001 | O3 | P002 | 3 x 4 = 12 | CTL09 PASS (E19) | 2 x 4 = 8 | Repeat a timed restore against an approved recovery target |

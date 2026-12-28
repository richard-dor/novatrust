# Enterprise risk assessment

**Orion Dynamics · Risk committee · Twelve-month outlook**

The two immediate priorities are public access to evidence and unauthorized workforce access. The [register](risks.csv) records the five scenarios, affected assets, owners and baseline findings. The ratings are ordinal judgments for this exercise. They do not estimate monetary loss.

## Rating method

Multiply likelihood by impact. Estimate inherent exposure without controls, then credit only the effects supported by current evidence. Exclude proposed changes and the separate simulated retest.

Score | Likelihood | Impact
---|---|---
1 | Exceptional combination of events | Internal correction only
2 | Unlikely but plausible | Limited rework within one team
3 | Credible during the year | Customer delay requiring support
4 | Likely given a known weakness | Material interruption or unauthorized changes
5 | Expected repeatedly without safeguards | Severe disclosure or widespread settlement harm

## Treatment order

| Scenario | Inherent → residual | Basis and next decision |
|---|---|---|
| R2 · Evidence exposure | 20 → 20 | Encryption does not remove the public read path. Require effective access restrictions immediately. |
| R1 · Workforce access | 20 → 16 | Multifactor authentication reduces one route to misuse. It cannot authorize the grant or remove departed users. |
| R3 · Investigation gaps | 16 → 12 | Logging exists. Verify the oldest retrievable event before relying on history. |
| R4 · Payment processor | 15 → 10 | Transport and supplier review reduce exposure. Verify the authenticity of payment callbacks. |
| R5 · Service interruption | 12 → 8 | A restore test supports recovery planning. Measure elapsed recovery time against the settlement deadline. |

Proposed escalation windows are immediate for scores 16–25, within a week for 10–15, within a month for 5–9 and quarterly for 1–4. Owners should provide evidence of treatment before requesting a revised rating.

[Return to M05](../README.md)

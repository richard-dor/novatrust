# Cyber renewal memorandum

**To the underwriting committee · Orion Dynamics · 15 December 2026**

**Recommendation — Defer favorable renewal terms.** Retained access, an exposed evidence store and an uncertain investigation window could increase response costs. The available records do not establish a loss event. This memorandum covers a fictional applicant and contains no premium estimate.

## Evidence supporting the decision

| Risk | Dated sample | Interpretation |
|---|---|---|
| R1 | CTL01 FAIL E11, CTL02 FAIL E12, CTL06 PASS E16 | Privileged MFA cannot establish approval |
| R2 | CTL03 PASS E13, CTL04 FAIL E14 | Encryption coexists with an exposed read path |
| R3 | CTL05 PASS E15, CTL10 UNKNOWN E20 | Event capture leaves the historical retrieval window unresolved |
| R4 | CTL07 PASS E17, CTL08 PASS E18 | Transport and provider review leave callback authenticity untested |
| R5 | CTL09 PASS E19 | The drill supplies no measured settlement recovery time |

The evidence identifiers refer to the [control workbook](../../GHM-1_%5BNovaTrust%20M1%5D/artifacts/workbook.csv). The five risk scenarios are recorded in the [risk register](../../GHM-5_%5BNovaTrust%20M5%5D/artifacts/risks.csv). A simulated account correction does not demonstrate that every session ended.

## Questions for the applicant

| Loss pathway | Question for management | Condition for reconsideration |
|---|---|---|
| Unauthorized payment changes | Which sessions and privileged grants remained usable after departure? | P007 reconciles departures, session invalidation and prior authorization for each grant. |
| Disclosure and response costs | How long was public access possible and which records were reachable? | P003 supplies a dated exposure analysis, corrected permissions and an independent read test. |
| Extended investigation | Can responders reconstruct changes throughout the required period? | P004 demonstrates retrieval of the oldest required event and documents any gap. |

Before extending the recommendation to business interruption, obtain a measured settlement recovery time and verify how processor callbacks are authenticated. A drill and protected transport leave those questions open.

## Limits of comparison

The [filing rubric](rubric.md) provides a separate procedure for examining public issuers. No primary filing pair has been assessed. The committee should withhold any comparative ranking.

[Return to M06](../README.md)

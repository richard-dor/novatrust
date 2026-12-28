# Evidence quality and reviewer decisions

**Product decision.** Present the quality of a record alongside the control finding. A high score can give a reviewer confidence that a control failed. E11 earns all four points and documents an access failure.

## Scoring model

For each expected evidence position, award one point each for a current date (15 December 2026), completed review, direct collection and zero edits. A missing record (ABSENT) and a record without an observation (NO_VALUE) both earn zero. Request collection for the first and clarification from the source owner for the second.

## Review queue · synthetic supplement

| ID | Control | Source | Score / 4 | Gaps |
| --- | --- | --- | --- | --- |
| E11 | CTL01 | access.SYS002 | 4 | None |
| E13 | CTL03 | cloud-config.SYS004 | 4 | None |
| E14 | CTL04 | cloud-config.SYS004 | 4 | None |
| E16 | CTL06 | access.SYS002 | 4 | None |
| E17 | CTL07 | cloud-config.SYS001 | 4 | None |
| E01 | CTL01 | access.SYS002 | 3 | stale |
| E02 | CTL02 | access.SYS002 | 3 | stale |
| E03 | CTL03 | cloud-config.SYS004 | 3 | stale |
| E05 | CTL05 | cloud-config.SYS003 | 3 | stale |
| E07 | CTL07 | cloud-config.SYS001 | 3 | stale |
| E10 | CTL10 | cloud-config.SYS003 | 3 | stale |
| E15 | CTL05 | cloud-config.SYS003 | 3 | unreviewed |
| E19 | CTL09 | cloud-config.SYS001 | 3 | indirect or unknown source |
| E04 | CTL04 | cloud-config.SYS004 | 2 | stale, unreviewed |
| E06 | CTL06 | access.SYS002 | 2 | stale, unreviewed |
| E12 | CTL02 | access.SYS002 | 2 | unreviewed, modified or unknown history |
| E08 | CTL08 | cloud-config.SYS005 | 1 | stale, indirect or unknown source, modified or unknown history |
| E09 | CTL09 | cloud-config.SYS001 | 1 | stale, unreviewed, indirect or unknown source |
| E18 | CTL08 | cloud-config.SYS005 | 1 | unreviewed, indirect or unknown source, modified or unknown history |
| E20 | CTL10 | cloud-config.SYS003 | 1 | unreviewed, indirect or unknown source, modified or unknown history |

## Challenge the ranking

E09 earns one point for zero edits. Its prior date, attestation and missing review explain the other three gaps. In the [baseline workbook](../../GHM-1_%5BNovaTrust%20M1%5D/artifacts/workbook.csv) E20 lacks a usable value. In this [supplement](trust.json), a current negative observation earns one point. Keep the scenarios separate when reporting quality.

## Retain the decision

Link the control and expected position to the observation, source, asset, reviewer and collection time. Compare the record digest with an independently retained copy when investigating a change. Record the reviewer’s conclusion and the next evidence request separately. The supplied metadata is synthetic and has no independent attestation.

[Return to M14](../README.md)

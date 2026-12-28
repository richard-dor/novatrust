# Quarterly access review workpaper

**Orion Dynamics · 15 December 2026 · Synthetic human accounts**

**Conclusion — Keep the review open.** Four accounts require investigation. The supplied totals reconcile across all three systems. No system has a recorded reviewer, decision or sign-off date.

[Findings](findings.md) · [Review sheets](packets.md) · [Source output](quarterly.json) · [Case study](../README.md)

## Control objective and scope

Each quarter, system owners should verify that human access remains appropriate to employment status and job duties, and that administrative rights have documented approval. The control owner should track exceptions through resolution and retain evidence of independent review.

This workpaper tests the preparation of a review at one cutoff. It covers six fictional accounts. It excludes nonhuman identities, application-level entitlements and any determination of financial reporting scope.

## Population reconciliation

| Source | Declared | Examined | Difference | Flagged |
|---|---:|---:|---:|---:|
| Amazon Web Services | 2 | 2 | 0 | 1 |
| GitHub | 2 | 2 | 0 | 1 |
| Identity provider | 2 | 2 | 0 | 2 |
| **Total** | **6** | **6** | **0** | **4** |

The count is by account, not by person. The review examined every row in the [supplied exports](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/data/quarterly-access.json). A file can omit an account and still agree with its own declared total. Obtain independent system totals before relying on population completeness.

## Procedure and decision criteria

1. Validate the three source names, cutoff date, required fields and account counts. Stop if the expected structure or population count fails validation.
2. Preserve the source system and account identifier. Match the person identifier to the [workforce roster](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/data/orion.json). Retain unmatched rows for review.
3. Apply each rule below. An account can trigger more than one rule. Count each flagged account once.
4. Compare each system’s detail rows with its summary. Submit all rows, including those without flags, to a reviewer who can evaluate business need.

| Code | Trigger | Review implication |
|---|---|---|
| UNMATCHED_OWNER | Person reference absent or missing from the roster | Establish accountability and purpose |
| ENABLED_LEAVER | Enabled account matches an inactive person | Investigate residual access immediately |
| UNAPPROVED_ADMIN | Enabled administrator has approval set to false | Investigate the grant and determine whether to revoke it |
| APPROVAL_UNKNOWN | Enabled administrator has no recorded approval value | Obtain evidence for the exact privilege and period |

A row without a flag passed only the automated checks. The rules do not test whether a current employee still needs a particular role.

## Closure and retention

Record each disposition, its rationale, supporting record, accountable owner and due date. After a change, obtain a new export and have an independent reviewer verify the affected grant. Reconcile all open items to the signed system decisions before closing the quarter.

The [comparison routine](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/quarterly.py) can compare corrected versions of the same cutoff. A missing row or changed person requires investigation. A cleared flag in a corrected file alone cannot establish when access changed.

**Evidence retained in this example** — normalized exports, workforce records, generated packets and [six automated checks](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_quarterly.py). Independent source totals, approvals, production changes and signed decisions remain outstanding.

# M03 · Access Review Automation

IT Operations and Assurance need to identify accounts retained after departure
and privileged access without approval. This GHM access review interpretation
uses an HR join and two additional tests on the privileged sample.

**[Findings and remediation report](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/access.md)** · [CSV](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/access.csv) · [Synthetic HR and account inventory](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/orion.json)

## Read the inventory

Entity | Key | Relationship and interpretation
---|---|---
HR person | P ID | Role, manager, active employment flag and reserved example address
Directory account | A ID | One person reference and a privileged flag on SYS002
Access observation | E ID | Account, asset, source, control, date and observed Boolean
Review row | Control and subject | Before and after values describe the named test, followed by its decision

## Review and disposition

1. HR (P010) supplies a dated employment snapshot. IT Operations (P007)
   supplies directory records. Reconcile record counts and timestamps before
   relying on the sample. Join account.person to the person ID. Unresolved
   references stop evaluation. Names and email addresses are display data.
2. For A01, compare inactive P012 to E11. Enabled access fails CTL01.
   P007 should disable access, invalidate sessions and retain a dated export.
   The sample retest simulates only the disablement.
3. For A02, P005 is active and privileged. E12 lacks approval, so CTL02 fails
   even though MFA passes in E16. Suspend privilege pending an independent
   decision. Require a dated, role-specific approval before reinstatement.
   This finding remains open after the A01 retest.
4. P006 independently compares new exports to the [evidence register](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M04.md)
   and sends unresolved R1 exposure to [risk review](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M05.md).

After [installation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/README.md), run `novatrust` then
`novatrust --remediate --output outputs/after`. Filter each printed directory's
`results.json` to module M03. [Verification](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/verification.md) compares the
three rows with the report. The [shared engine](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/core.py)
samples two fixed accounts from twelve HR records representing a workforce of
250. It does not enumerate additional accounts or connect to a directory,
revoke credentials, verify tickets or establish population completeness.

[Testing kit](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M01.md) · [Catalog](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/README.md)

## Quarterly review exercise

From the repository root with dependencies installed, run

```sh
PYTHONPATH=src python -m novatrust.quarterly
PYTHONPATH=src python -m unittest discover -s tests -p test_quarterly.py
```

The [review](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/quarterly.py) joins three separate
[synthetic exports](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/quarterly-access.json) to
the reference HR sample by person ID. Each packet lists every account,
exceptions and blank sign-off fields. Account IDs are local to a system.
This supplement leaves the original directory sample unchanged.

At quarter close, reconcile each export to its source count and cutoff.
Stop on missing systems, invalid fields, mismatched totals or stale dates.
Investigate unmatched human owners even on disabled accounts. Escalate
enabled leavers and explicitly unapproved administrators immediately.
Obtain missing approval evidence separately. Review every remaining
entitlement with the system owner, record a reviewer, decision and date,
then preserve the original packet alongside tickets and retest results.

The quarterly objective requires a complete population, independent review
and documented disposition of each exception. This December 15 snapshot
demonstrates the workflow only. No owner has signed and no access changed.

### Compare corrected exports

Use `recheck(original, corrected)` on two complete exports for the same
December 15 cutoff. It compares exceptions by system, account and issue.
For example, replacing an unknown approval with an explicit denial sends
the previous question to REVIEW and opens a NEW unapproved administrator
finding. The [tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_quarterly.py) reproduce this case.

MISSING and IDENTITY_CHANGED require investigation. Even a resolved owner
needs confirmation of the new binding. CLEARED_IN_SNAPSHOT means the same
account and person have no current flags. It grants no sign-off. Both runs
use the same HR sample. This comparison cannot prove a later remediation
or detect an account absent from both submissions.

### What I would do differently in production

Reconcile paginated exports against independently obtained source totals
and bind approvals to the exact grant and review period. This costs more
than trusting a declared count but catches omitted pages. HR and identity
owners should verify effective dates and classify service accounts before
the join. Keep identifiers and signed decisions in restricted storage.

### Lessons learned

The [six-account exercise](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_quarterly.py) flags one AWS
account, one GitHub account and two identity accounts. GitHub A02 is a
disabled leaver while identity A01 is still enabled for that same person.
Joining only by person would hide that difference. A missing approval
also requires evidence collection even when no denial exists.

Delivery and verification are partial. Owned exports, independent review
and acceptance remain outstanding. Shipping is blocked.

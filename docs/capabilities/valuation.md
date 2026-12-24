# Valuation risk brief · 16 December 2026

Parcel Finch is a fictional lender service. It joins deed records and field
photos to recent sales, estimates collateral value and sends signed reports
to lender portals. The risk committee must decide whether to expand automated
delivery to another region.

**Hold expansion.** Sales feed changes can distort every estimate before
anyone sees a bad report. Shared report links can expose occupied homes and
borrower records across lenders. Assign the data lead and portal lead today.
Resume only after a replay rejects unit changes and two isolated test tenants
cannot retrieve each other's exports. Require the committee to review both
results and the high risks below within a week. Accepting map delay would
leave the confidentiality and pricing decisions open.

## Register

Use the [twelve-month rubric](M05.md#rate-a-scenario). L and I are
illustrative current likelihood and impact. The score excludes planned
treatments. No incident frequency or actual customer losses were measured.

ID | Asset and loss path | L | I | Score | Owner | Treatment and verification
---|---|---|---|---|---|---
V01 | Sales feed switches area units and inflates estimates | 4 | 5 | 20 | Data lead | Quarantine changes and replay known parcels
V02 | Portal links cross tenants and reveal borrower addresses | 4 | 5 | 20 | Portal lead | Bind each download to tenant and test denied reads
V03 | Stale deed cache assigns a lien to the wrong owner | 3 | 4 | 12 | Records lead | Enforce source age and replay a transferred title
V04 | Sparse rural sales bias the model against remote applicants | 3 | 5 | 15 | Model lead | Route thin cohorts to appraisal and compare regional errors
V05 | Reused field photos conceal structural damage | 3 | 4 | 12 | Field lead | Bind capture to inspection and challenge duplicates
V06 | Bulk report signing key leaks and enables forged valuations | 2 | 5 | 10 | Security lead | Isolate signer and rehearse revocation
V07 | Flood map outage delays manual research | 2 | 3 | 6 | Operations lead | Queue affected orders and rehearse manual lookup
V08 | Parcel split creates duplicate collateral entries | 3 | 3 | 9 | Registry lead | Reconcile lineage and replay a split deed
V09 | Disputed appraisal notes persist in expired archives | 2 | 4 | 8 | Privacy lead | Apply retention rules and verify expiry after restore
V10 | Rounding differences require internal worksheet correction | 2 | 2 | 4 | Finance lead | Pin rounding mode and compare boundary fixtures

## Fictional decision record · V07 only

Training decision dated 2026-12-16. The fictional operations director accepts
a residual score of 6 through 2027-01-15 because the manual queue protects
valuation accuracy at the cost of slower turnaround. The operations lead
checks the queue daily. A delay over one business day voids the decision
and triggers committee review. Reassess on 2027-01-08 using delay counts
and the manual drill. Expiry requires fresh disposition. Sign-off is
simulated by role only. No real signature or authority is asserted.

## What I would do differently in production

The model owner should calibrate ratings with backtests and appeal outcomes.
Independent reviewers should sample low-volume regions despite higher review
cost. Record a named approver and a tamper-evident decision history before
relying on any exception.

## Lessons learned

V01 and V02 receive different scores but both block expansion. A ranking
alone cannot express either prerequisite. Recompute all ten scores and
check the decision window from the repository root with
`python -m unittest discover -s tests -p test_valuation.py`.
Delivery and verification are partial. Calibration, real sign-off and
shipping remain outstanding.

# M20 and M21 · Extended development intake

These capabilities extend the [M15–M19 intake](GHM-15-19-intake.md).
The initial release remains M01–M14. Intake records scope only.
It grants no authority to provision, scan or modify a live system.

## M20 · SSP and enclave configuration reconciliation

An assurance analyst compares eight fictional access and audit commitments
in a system security plan with observed settings. Record the assignment,
enforcement mode, observation date and source for each conclusion.
Distinguish a demonstrated mismatch from missing evidence. Trace each
proposed assessment objective to its edition and require a reviewer to
confirm the mapping. Propose a plan correction without silently relaxing
the control target.

Candidate dependencies include the control catalog, identity population,
endpoint inventory and evaluation contracts. Synthetic policy records
cannot substantiate a tenant export or a CMMC readiness claim.

## M21 · Configuration reassessment and remediation tracking

An operator needs to determine which findings remain after an authorized
configuration change. Preserve the following acceptance checks separately.

| Check | Evidence required |
|---|---|
| AC01 | Baseline OpenSCAP results and profile identity |
| AC02 | Authorized change record for controlled Ansible remediation |
| AC03 | Fresh reassessment on the same asset, profile and edition |
| AC04 | Stable asset and rule identifiers with source locators |
| AC05 | Residual findings in the shared M16 tracking process |
| AC06 | Explicit comparable passing evidence before closure |
| AC07 | Separate human exception decision, rationale and expiry |
| AC08 | Before and after rates with denominators and unknowns |
| AC09 | Reproduction steps, limitations and verified lessons |

M16 is a candidate dependency. Missing findings alone cannot demonstrate
remediation. A simulation can test correlation without establishing actual
scanner execution or a successful system change.

[Roadmap](../roadmap.md) · [Catalog](../capabilities/README.md)

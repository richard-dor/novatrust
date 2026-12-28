# Control testing workpaper

**Orion Dynamics · 15 December 2026 · Assurance review**

**Recommendation — Keep two exceptions and one evidence request open.** A simulated account correction resolves the selected departure test. The outstanding issues concern administrative approval, public access to evidence and the ability to retrieve historical logs.

## Test design

The unit of examination is a specific control and subject at the cutoff. The [selection plan](sampling.csv) pairs each of ten targeted records with a reason for selection and the expected value. Selection favors consequential failures. It does not support a population failure estimate.

For each row, compare the expected state with the observed state. Record Pass for agreement, Fail for disagreement and Unknown when the required observation is missing. CTL01 expects an enabled flag of false because the subject has left the company. CTL05 expects logging to be true. Applying one Boolean test to both would misclassify a result.

## Review of exceptions

| Item | Baseline | Retest | Evidence needed before closure |
|---|---|---|---|
| F01 · E11 | Fail | Pass in sample | Departure time, session invalidation and a new account export |
| F02 · E12 | Fail | Fail | Prior authorization for the grant or independently verified removal |
| F03 · E14 | Fail | Fail | Effective permissions and a denied anonymous read test |
| G01 · E20 | Unknown | Unknown | Approved retention window and oldest retrievable event |

The [workbook](workbook.csv) shows the six unchanged passes. The [findings log](findings.csv) identifies the accountable people. Only the state of account A01 changed in the retest. The original [baseline output](results.json) remains separate from the simulated correction.

## Review decision

Route F01 and F02 to identity operations, F03 to the storage owner and G01 to the logging owner. The assurance reviewer should compare new records with the original subjects and dates before changing a disposition. The sample contains no Linux host benchmark results or independent sign-off.

[Return to M01](../README.md)

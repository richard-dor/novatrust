# M01 · Sampling and exception workpaper

The assurance reviewer can join the [sampling sheet](sampling.csv) and
[findings log](findings.csv) to the [testing workbook](../samples/workbook.csv)
by control and evidence ID. The review date is December 15, 2026. Each
selection is a targeted sample of one for the stated risk. No random
selection or population inference is supported.

Read the manual procedure and request in the workbook. For a valid,
current observation on the designated subject, compare the observed
Boolean with the expected one. A difference fails. Missing or stale
observations remain unknown. A malformed input stops the run. Apply the
departure rule only to the confirmed leaver and the two privileged checks
only to an eligible administrator. A finding can remain open after a
different control on the same asset passes.

## Exception record F03 · open

| Field | Recorded position |
|---|---|
| Scope | Synthetic evidence store SYS004, owner P003, control CTL04 |
| Criterion | Anonymous retrieval must be denied |
| Observation | E14 declares private access false at baseline and retest |
| Impact | Someone outside the authorized audience could read assurance records |
| Cause | Undetermined pending the effective resource policy and grant history |
| Containment requested | Restrict distribution and investigate existing exposure |
| Correction requested | Remove public grants under an approved change |
| Validation | Have a separate reviewer examine fresh effective permissions and an authorized denial test |
| Decision | Open, no risk acceptance or waiver granted |
| Sign-off and target date | Unassigned pending owner disposition |

The storage proposal remains blocked. A proposed-change exception would
not change E14 or close F03. The A01 simulation changes E11 only. F01
records a sample retest and leaves session revocation unverified.
G01 requires evidence collection before any compliance conclusion.

## Trace the simulated retest

Read Observed Boolean and Retest Boolean alongside Baseline and Retest.
Only E11 changes from true to false. The other nine rows carry the same
observations forward at the same cutoff. No fresh export was collected.
The [CLI regression](../../../tests/test_itgc_workpaper.py) runs both modes
in separate temporary directories and checks both JSON reports against
the sheet and findings log. It requires unchanged subject, source, owner
and evidence IDs. E14 stays false and E20 stays missing. The separate
scanner observation and preventive block must also remain unchanged.

## Verification and lessons learned

Run from the repository root with dependencies installed.

```sh
PYTHONPATH=src python -m unittest discover -s tests -p test_itgc_workpaper.py
```

The [checks](../../../tests/test_itgc_workpaper.py) reconcile the two sheets
against the reference records. The expected pass, fail and unknown counts
move from 6/3/1 to 7/2/1. E13 passes while E14 fails. Encryption at rest
does not establish that anonymous access is denied.

## What I would do differently in production

The control owner should provide an independently reconciled population.
Have the reviewer sample changes, exceptions and ordinary records across
the period. Retain raw outputs and record the actual review time. This
increases collection effort but allows a reviewer to distinguish a single
corrected sample from evidence of sustained operation.

This supplement preserves synthetic acceptance. Two owned Linux
benchmark tests, raw outputs, human sign-off and shipping remain open.

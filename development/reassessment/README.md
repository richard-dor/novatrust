# M16 and M21 · Which findings can close?

An assurance analyst needs to distinguish an observed recovery from a
finding that disappeared because a collector skipped a check. This
development exercise uses fictional observations. It lives outside the
installable package and the initial release scope.

Run from the repository root with project dependencies installed.

```sh
PYTHONPATH=src python -m development.reassessment.review
PYTHONPATH=src python -m unittest discover -s tests -p test_reassessment.py
```

## Reconcile the inventory

Run `PYTHONPATH=src python -m development.reassessment.register` for CSV
output from the [register](register.py). Compare the finding column with
the JSON report IDs. Eight expected asset and rule pairs yield three open
findings, two closed findings, two pairs passing both runs and one review.
The archive check went from error to notchecked. It has no explicit failure
and therefore no finding ID, but still needs evidence. A missing observation
appears as missing even when a whole asset disappears from the retest.
This comparison cannot detect assets omitted from the original inventory.

## Read the workpaper

The [inventory](inventory.json) lists two fictional AWS compute assets
and one Linux guest. It records system, owner and expected checks.
The [baseline](baseline.json) and [retest](retest.json) use a simplified
JSON projection. No provider, scanner or configuration tool ran.
The [manifest](sha256.json) pins the input bytes. Retain the reviewed
revision separately because anyone editing both data and hashes could
otherwise change the evidence.

The [reviewer](review.py) checks the input digest and rejects unexpected
assets, duplicate observations, mismatched editions and noncomparable runs.
Each module expects every listed rule for each of its assets. The review
date is December 15, 2026. The second run must be on that date and the
first within the preceding 30 days. Different run IDs are mandatory.

Each plan of action and milestones (POA&M) row identifies an asset, owner,
rule, first failure, severity, due date, proposed action and latest outcome.
The stable ID includes module, asset, rule, profile and edition. Proposed
deadlines are 30, 90 and 180 calendar days for high, moderate and low
severity respectively. These are exercise settings and carry no federal
authorization. A fresh explicit pass closes a baseline failure only when
both populations are complete. Errors and missing observations are unknown.
Unknown checks stay in the denominator. Missing checks also prevent
closure across that module. No inferred pass or automatic risk acceptance.

| Exercise | Baseline | Reassessment | Disposition |
|---|---|---|---|
| M16 | 2 of 4 pass | 2 of 4 pass | AWS01 patch closes, AWS02 support stays open and AWS02 patch opens |
| M21 | 1 of 4 passes | 2 of 4 pass | Audit closes, idle remains open, archive remains unknown |

## Replay the synthetic XML pair

Run `PYTHONPATH=src python -m development.reassessment.xccdf` from the root.
The [adapter](xccdf.py) reads [baseline](baseline.xml) and [retest](retest.xml)
fixtures derived from the JSON exercise. These are fictional fragments using
the XCCDF 1.2 namespace. They provide a round-trip check only. No native
OpenSCAP export, schema conformance or independent scan is claimed.

Only the demonstrated ASCII TestResult subset is supported, up to 32 KiB
per file. It requires a single target, profile, edition and midnight UTC
cutoff. Unsupported structures, declarations and entity references are
rejected. The command checks both projections against the pinned JSON
before comparison and reports the XML hashes. See the [negative tests](../../tests/test_xccdf.py)
and [proposed change and rollback record](remediation.md).

## M21 acceptance boundaries

- AC01 and AC03 use synthetic data for both runs. Native OpenSCAP evidence
  and a same-profile assessment on an authorized guest are outstanding.
- AC02 is a proposal only. Review the audit collection change with the
  owner, identify the rollback point and require a repeat observation of
  event continuity. No Ansible configuration or remediation was executed.
- AC04–06 exercise normalization, shared tracking and evidence-linked
  closure. The JSON projection omits native report parsing.
- AC07 uses a separate simulated decision in the tests. Only the fictional
  reviewer P006 can mark an exception active, never for their own finding.
  Expiry is exclusive. A decision cannot close the finding. No real human
  approval exists.
  Copy the finding ID and binding from an open row for this exercise.
  The ID tracks the issue over time. The binding covers its asset record,
  rule definition and both complete scan documents, ignoring row order.
  Changing a run requires fresh review even for an unrelated edit. Closed
  findings reject decisions. The binding does not authenticate the reviewer.
- AC08 and AC09 use the table and reproduction commands above.

## What I would do differently in production

An independent evidence custodian should authenticate collection identity,
sign the inventory and timestamp each run. Validate scope against provider
inventory before relying on a complete result. Track reopened findings
across more than two runs and obtain a signed exception with a bounded
rationale. This adds reconciliation work but protects against omitted
assets and stale approvals.

## Lessons learned

The AWS pass percentage did not move even though one exposure changed
assets. The [tests](../../tests/test_reassessment.py) therefore assert
identities, dates and closure evidence separately from percentages.
Both capabilities have partial delivery and verification. Live testing,
independent review, a formal inventory workbook and shipping remain open.

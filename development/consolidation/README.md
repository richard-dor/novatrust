# M15 · Which audit requests can share a collection?

An audit coordinator has nine [original requests](requests.json) across
three fictional SOC 2, ISO and HIPAA worklists. The labels identify audit
streams only. No framework text, applicability decision or legal equivalence
is implied.

Run from the repository root with project dependencies installed.

```sh
PYTHONPATH=src python -m development.consolidation.worklist
PYTHONPATH=src python -m unittest discover -s tests -p test_consolidation.py
```

The [planner](worklist.py) checks owners against the reference systems and
controls. Each proposed ask retains every originating request ID and audit.
An explicit [fictional review](reviews.json) binds a set of request records
by digest along with their control definitions and system records. Changes
to those references require reconsideration. The exercise requires P006
to remain an active assurance lead. A copied decision trail preserves the
original split if a caller later edits its inputs. Only identical internal asks
within one reviewed group may share collection. Owner, asset, control,
artifact, period, maximum age in hours and audience must agree. Restricted
asks always stay separate. Each audit still assesses its evidence separately.

## Inspect the proposed worklist

- P007 collects one November exit log for S1 and I1. H1 is restricted.
- P003 collects key settings for S2 and I2. The simulated correction keeps
  H2 separate for a dedicated sample.
- P002 retains three asks. S3 and I3 lack a review. H3 needs fresher data.

This reduces nine proposed collections to seven, or 22.2%. Removing
the simulated reviews restores nine. Actual human corrections and realized
savings are unverified. Nothing is sent to owners.

## What I would do differently in production

Authenticate each decision and its correction history independently of
request data. Require evidence owner and auditor agreement on sample
boundaries, delivery rights and retention. Separate delivery channels
may cost more but prevent unauthorized sharing.

## Lessons learned

I3 and S3 have identical collection attributes. The [regression cases](../../tests/test_consolidation.py)
keep them separate without explicit review. Matching fields alone cannot
establish equivalence. Delivery and verification are partial. Rights review,
independent mapping and real human corrections remain open. Shipping is blocked.

# M04 · PBC Evidence Management

An audit coordinator needs to separate what the team has provided from what
the evidence proves. This GHM provided-by-client tracker interpretation uses
a request per sampled control with a separate review disposition.

**[Open the request register](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/requests.md)** · [Download CSV](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/requests.csv) · [Owner directory](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/orion.json)

## Collection and quality review

1. Filter to Baseline. Send each owner the request, subject, source, cutoff
   and a due date agreed at [kickoff](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M02.md). Use case and evidence ID
   together as the request key. Retain a working copy with submission date,
   restricted artifact location and reviewer initials. Keep originals private.
2. Match the source, asset, account if applicable, control and date against
   the request. Quarantine mismatches and ask for a corrected export.
   The [shared validator](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/contracts.py) rejects invalid bindings
   with the [evaluator](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/core.py). The sample cutoff is
   15 December 2026 UTC and only same-day observations qualify.
3. P006 checks collection method, alteration history, completeness and
   redaction. A reviewed submission can expose a failure (E11). An automated
   PASS can await human review (E15). Preserve both fields.
4. Escalate missing E20 to P002 for a retention export. In the separate
   stale drill, E13 is one day old. Request a refresh and retain both
   versions. Both cases yield UNKNOWN. Never substitute an older observation.
5. Record disputed evidence, reason, owner and expiry separately. Escalate
   overdue requests to P001. A policy exception cannot close a failed test.
   Reperform the [test](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M01.md) and retain the new decision alongside the old.

After [installation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/README.md), run `python scripts/generate_wave.py`
from the root to refresh both examples. [Verification](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/verification.md) checks
the drill independently. The tracker provides synthetic snapshots. Collection,
notifications, restricted storage and approvals remain external responsibilities.

[Access review](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M03.md) · [Catalog](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/README.md)

## Forty-request audit snapshot

Run from the repository root after installing dependencies.

```sh
PYTHONPATH=src python -m novatrust.requests
PYTHONPATH=src python -m unittest discover -s tests -p test_requests.py
```

The [register](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/requests.py) asks each system owner for
a sample, design document, population and activity record per control.
Only the samples bind to existing observations. The other 30 asks are open.
Candidate criteria require review. Sample evidence is assessed at December
15, 2026. The coordinator reviews outstanding work on December 16. An
unready request is late only after its due date. Rejection takes priority
over pending review. A missing response carries no checklist assertions.

### Synthetic quality checks

The evaluator checks source and subject bindings first. For P006 the
following rows show collection quality separately from the sampled test.

Evidence | Current | Direct | Unchanged | Reviewed | Action | Result
---|---|---|---|---|---|---
E11 | Yes | Yes | Yes | Yes | Ready, escalate finding | FAIL
E12 | Yes | Yes | No | No | Reject, request original | FAIL
E15 | Yes | Yes | Yes | No | Await review | PASS

### Replay a replacement

Run `PYTHONPATH=src python -m novatrust.resubmission` for the fictional
E12 correction. The original export had one modification. The replacement
represents a newly supplied original with zero modifications. Both versions
are retained in memory and the replacement awaits review. No file is changed.

The [exercise](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/resubmission.py) accepts sample requests
only. A separate fictional P006 decision must reference the binding returned
for that pair of submissions. The [tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_resubmission.py)
show that accepting collection quality clears the outstanding request while
the failed grant check remains open. The digest cannot authenticate the
reviewer or distinguish two deliveries with identical content. No actual
review is recorded. Keep the full exercise output confined to synthetic data.

### What I would do differently in production

Require a separate reviewer to check redaction and completeness against
immutable originals. This adds review time but avoids trusting self-reported
metadata. The audit lead should replay late, disputed and resubmitted
items against submission history before enabling notifications.

### Lessons learned

E11 and E15 demonstrate why evidence readiness and compliance require
separate fields. The [tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_requests.py) also exercise
a stale submission, missing record and mismatched account. Delivery and
verification remain partial. This simulation records no human approvals
or live submissions. Shipping remains blocked.

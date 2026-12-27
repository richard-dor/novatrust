# M14 · Evidence quality for assurance reviewers

A reviewer needs to distinguish a reliable report of a failure from a weak
claim of success. An evidence owner needs to know what to collect again.
The [reference scenario](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/engineering/nvt-5.md) has 19 observations and a
missing retention result. The [supplement](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/trust.py)
replaces only that slot in memory with a fictional negative observation.

## Review workflow

1. First check coverage. A missing value scores zero with a missing flag.
   Reject invalid source, subject, control or future date before ranking.
2. Inspect the weakest records first by reading from the bottom. Each present
   value earns one point each for collection on 2026-12-15, review, direct
   collection and zero declared edits. Ties sort by ascending evidence ID.
3. Route gaps to the source owner for recollection or review. Keep the
   separate control result even when evidence earns all four points.

```mermaid
erDiagram
    CONTROL ||--o{ SLOT : requires
    SLOT ||--o| OBSERVATION : holds
    SOURCE ||--o{ OBSERVATION : declares
    ASSET ||--o{ OBSERVATION : concerns
    SLOT ||--|| RANKED_ROW : produces
```

From the repository root with project dependencies installed, run

```sh
PYTHONPATH=src python -m novatrust.trust
PYTHONPATH=src python -m unittest discover -s tests -p test_trust.py
```

## Trace the source record

ABSENT means the slot has no record. Request collection. NO_VALUE means a
record exists but supplies no observation. Ask its source owner to explain
the gap. Both score zero. OBSERVED includes negative observations. Compare
record_sha256 for the same slot across runs to detect changes even when
the score stays constant. It covers the slot ID and full input record in
a compact JSON array with sorted object keys. An absent slot has no digest.
This comparison assumes an independently retained reference copy.

## Lessons learned

The first hand calculation gave E09 two points. Its date is prior, it is
unreviewed and attested, so only zero edits earns credit. The corrected
[fixture expectations](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_trust.py) distinguish all 20 positions
even with reversed input. E20 earns one point for freshness despite a
negative value. Missing E20 in the original still earns zero.

## What I would do differently in production

Source owners should sign immutable collection records. Reviewers should
verify signatures, timestamps and replay protection before trusting declared
history. Key rotation and retention add operational cost. Test rejection
of forged and replayed records before enabling automated routing.

Delivery and verification are partial at synthetic depth. Provenance is
declared, independent review is pending and shipping is blocked.

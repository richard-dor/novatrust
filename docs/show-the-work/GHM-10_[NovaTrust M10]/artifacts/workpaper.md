# Archive control catalog review

**Decision.** Send the 25 proposed mappings to independent review. The [validation summary](coverage.json) records zero reviewed mappings. The fictional archive policy supplies the five requirements below.

| Proposed internal requirement | Example objective | Evidence to request |
|---|---|---|
| INTAKE | Prevent duplicate delivery on retry | Delivery attempts and inventory |
| ACCESS | Enforce temporary grant duration | Grant times |
| INTEGRITY | Detect gaps in event sequences | Partition offsets |
| RETENTION | Honor preservation orders | Holds and deletion events |
| RESILIENCE | Measure recovery time | Drill timeline |

## Review a preservation order

Find the objective for legal holds in the [catalog](archive-controls.v1.json). Trace the requirement to the proposed mapping, implementation and manual procedure. Obtain an active hold record, the affected object identifiers and deletion events for the same interval. Check whether an object subject to the hold could be deleted. Record unresolved identifiers as gaps.

## Acceptance record

For each mapping retain the exact requirement revision, reviewer, rationale, evidence period and decision. Reject references that point to the wrong requirement even if both identifiers exist. A structural check can establish that the reference resolves. A reviewer must determine whether the procedure addresses the obligation. No archive system was tested here.

[Return to M10](../README.md)

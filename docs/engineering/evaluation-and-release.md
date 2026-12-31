# Evaluation and release

**State:** Governing target criteria · v1.1 · evidence pending

![Release decision flow](../assets/diagrams/release.svg)

## Additional scale gates

[AMD-03 §6](../decisions/BIP-AMD-03-enterprise-simulation-and-assurance-at-scale.md) adds SG01–SG10 to the original gates below.
[003A](../architecture/enterprise-blueprint.md) provides S0 regression evidence
and checks S1 configuration assumptions. Inventory generation, catalog rights,
population evaluation, accuracy, correlation, benchmarks, human governance,
consumability measurements and release authorization remain open. Wave 1
synthetic MVP acceptance alone cannot close RG01 or authorize a tag.

## Community Preview approval · 28 December 2026

Richard Dor authorized **v0.1.0-preview.1** as a GitHub pre-release for M01–M14 at synthetic MVP depth only. This narrow amendment permits this preview tag after passing CI and package verification. It does not waive or close any full-release criteria (RG01–RG10) or scale criteria (SG01–SG10). All 425 Orion control inclusion decisions remain pending individual review. No production readiness, live enforcement or certification is implied.

## Required exit criteria for the full release

| Gate | Required evidence | Current status |
|---|---|---|
| RG01 | All fourteen initial capability acceptance criteria and explicit limits | Pending |
| RG02 | Clean clone, documented install and single-command synthetic scenario | Pending |
| RG03 | Ten controls; reproducible PASS, FAIL and UNKNOWN; malformed/missing evidence cannot pass | Pending |
| RG04 | Deliberate failure fixed and reevaluated; schema and broken reference negative tests | Pending |
| RG05 | Version-specific Prowler contract, valid and invalid fixture tests; fixture/live distinction | Pending |
| RG06 | M12 blocked/valid/expired policy cases; M13 joined check; M14 transparent trust ranking | Pending |
| RG07 | Result provenance and traceability; hashes only where useful | Pending |
| RG08 | Least-privilege CI, schema validation and tests, actual output | Pending |
| RG09 | Rights, license, secrets, confidentiality, attribution and generic fixture review | Pending |
| RG10 | Explicit authorization and verified release settings/tag | Pending |

No fixed time ceiling. Record effort and blockers. Do not tag v0.1.0 if required gates fail unless the maintainer explicitly approves a further amendment. Original GHM assignment depth is not equivalent to initial acceptance. See [BOOT-06](../decisions/BIP-BOOT-06-mvp-specification.md), [AMD-01](../decisions/BIP-AMD-01-outcome-based-release.md) and [roadmap](../roadmap.md).

## Following a synthetic result

Run the [two CLI examples](../../README.md) and compare the evidence lineage
tables. Join each result to its original observation by evidence ID in
`results.json` under `lineage.slots`. A null slot means absent. Its date
when present is the collection day. The result timestamp is the simulated
evaluation cutoff. The v2 test set uses the catalog and the checks in
[core.py](../../src/novatrust/core.py). Preserve the exact source revision
with each report. Compare `lineage.original` with `results` to see the
effect of the optional E11 simulation.

The SHA-256 values identify parsed JSON serialized with Python's sorted keys,
compact separators, default ASCII escaping and UTF-8 encoding. Recompute
from trusted inputs to detect changes. Anyone able to replace both data and
digests can recompute them. A source review flag identifies no reviewer.
Use the [review queue](review-queue.md) for the separate fictional decision
record, expiry and reopening. Neither operation grants real approval.

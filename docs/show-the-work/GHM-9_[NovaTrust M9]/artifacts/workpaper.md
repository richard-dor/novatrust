# M09 · Check cloud evidence and collection gaps

The assurance lead needs to know which storage controls failed and
whether a daily collector actually delivered evidence. Run the offline
exercise from the checkout with project dependencies installed.

```sh
PYTHONPATH=src python -m novatrust.monitoring
PYTHONPATH=src python -m unittest discover -s tests -p test_monitoring.py
```

The [monitor](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/monitoring.py) takes one finding from
the [existing synthetic scanner projection](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/engineering/nvt-5.md)
and joins [nine fictional facts](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/monitoring.json)
on bucket and timestamp. The nine additional facts are scenario inputs.
They were never collected from a cloud account.

| Check | Local expectation | Observed exercise result |
|---|---|---|
| CTL04 visibility | Scanner reports private access | FAIL |
| Encryption | KMS or AES256 | PASS |
| Transport | Require TLS | PASS |
| Access logs | Enabled | PASS |
| Versioning | Enabled | PASS |
| Log retention | At least 90 days | FAIL |
| Replication | Enabled | PASS |
| Restore test | Within 90 days | UNKNOWN |
| Policy review | Within 30 days | PASS |
| Deletion protection | Enabled | FAIL |

Thresholds and SOC 2 references are proposals. Ask the storage owner to
review exposure, retention and deletion controls and provide the missing
restore record. Never clear a failure based on a missing collection.

## Verify history

The report records the fixture time in UTC and SHA-256 digests of the
sorted, compact JSON inputs and report body. The 14-day window ending
on the fixture date has one synthetic entry and 13 null days. No elapsed
live monitoring is claimed. The separate transport exercise changes a
copy in memory and produces PASS, FAIL, PASS. It creates no historical
records and makes no configuration change.

The history check regenerates all ten results from the repository fixtures
by default. To compare other synthetic inputs, pass a separately selected
list of (facts, scanner) pairs as the sources keyword argument to history.
Two source pairs for one UTC day are ambiguous. A source without a report
leaves a gap. A report without a matching source is rejected even if its
digest was recomputed. Anyone who controls both inputs and reports can
still replace both, so keep the reference revision independently.

## What I would do differently in production

Use separately approved read-only collection with a trusted clock,
independent signatures and immutable daily storage. A digest carried
beside a report cannot authenticate a malicious rewrite. Reconcile each
expected asset and rule before reporting coverage. Budget for retention
and review collection failures separately from control failures.

## Lessons learned

A valid replacement digest can accompany a duplicated rule. The
[regression tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_monitoring.py) also check the complete
rule set and candidate references. Delivery and verification are partial.
Live scans, scheduling, elapsed history, supervised break and repair,
independent assessment and shipping remain open.

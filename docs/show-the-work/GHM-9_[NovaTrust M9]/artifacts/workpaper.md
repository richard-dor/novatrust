# Storage assurance review · 15 December 2026

**Escalate three failed checks and request recovery evidence.** The local report combines one scanner observation and nine configuration facts for one fictional asset. It covers one day of a fourteen-day reporting window.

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

## Assign the follow-up

| Owner | Action | Evidence required to close |
|---|---|---|
| Storage administrator | Resolve public access and deletion protection separately | Updated access and deletion settings plus independent repeat checks |
| Logging owner | Investigate retention below the exercise threshold | Dated policy export and repeat measurement against 90 days |
| Recovery lead | Locate the most recent restore exercise | Dated restore record, asset identifier and outcome |
| Collection owner | Investigate the thirteen days with no observations | Run history and source records for each day that can be recovered |

## Interpret the history

Compare the calendar with the transport security simulation in the [monitoring output](monitoring.json). The pass, fail and recovery sequence demonstrates how a rule reacts to a change. It supplies no additional days of collection. Keep the historical gaps visible even if the next run succeeds.

[Return to M09](../README.md)

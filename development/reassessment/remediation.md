# LAB01 · Proposed change and verification record

This is a design exercise. No host, change ticket, playbook run or
authorization exists. P003 is the fictional system owner. The December
10 and December 15 observations describe the same guest and profile.
The second observation cannot establish what caused the change.

## Before a separately authorized lab exercise

Confirm asset ownership, the guest identity, a recovery console and an
isolated maintenance window. Record the image, operating system, benchmark
edition, selected profile, content digest and selected rules. Have the
system owner approve a restorable snapshot and verify that the independent
reviewer can retrieve baseline results. Stop on a mismatch.

Review a proposed ComplianceAsCode Ansible remediation against the selected
rules and the guest version. Reject unrelated changes. Retain the reviewed
diff, pre-change settings, expected effects and rollback plan. An operator
would need separate authorization before applying anything.

| Rule | Proposed action | Acceptance evidence | Hold or rollback condition |
|---|---|---|---|
| AUDIT | Restore audit event collection and forwarding | Same-rule pass plus a benign event correlated at source and destination | Missing events, interruption or excessive disk growth |
| IDLE | Align inactivity locking with the approved profile | Same-rule pass and timed lock with successful authorized unlock | Administrator lockout or interrupted critical sessions |
| CLOCK | Preserve the passing time source | Confirm synchronization before comparing event times | Drift makes the event sequence unreliable |
| ARCHIVE | Obtain a supported retention observation before changing settings | Complete rule output and a retrievable historical event | An error or skipped rule leaves a gap |

## Decision after verification

The synthetic AUDIT result changes to pass. IDLE remains open. CLOCK
passes both times. ARCHIVE changes from error to skipped and still needs
evidence. Two of four checks pass on retest. No waiver is recorded.

For a future lab, pause on a rollback condition. The authorized operator
would restore the reviewed prior settings or snapshot, preserve both run
records and verify access, collection and time synchronization. Require
a fresh comparable assessment before reconsidering closure. Keep any
temporary exception separate with a named reviewer, rationale and expiry.

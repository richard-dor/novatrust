# Storage change decision record

**Disposition.** Block the proposed change to the SYS004 archive bucket. The simulation evaluates one proposal at three decision points. Encryption and logging remain enabled throughout. Public access is the unresolved condition.

| Evaluation | Private access · CTL04 | Encryption · CTL03 | Logging · CTL05 | Overall |
|---|---|---|---|---|
| 15 Dec 2026, initial | Block | Allow | Allow | Block |
| 15 Dec, owner exception | Exception | Allow | Allow | Exception |
| 16 Dec, expiry | Block | Allow | Allow | Block |

## Verify the exception

Compare the digest in each [decision record](plan.json). All three identify the same proposal. The simulated approval from asset owner P003 applies to CTL04 on 15 December. Its validity ends at the start of 16 December. The change becomes blocked again without an edit to the proposed configuration.

## Conditions for closure

The infrastructure owner should remove public access and submit a fresh proposal. Retain the new digest, all three rule decisions and an independent check of the resulting configuration. This local evaluation reads a normalized proposal. It neither parses a live deployment plan nor changes infrastructure.

[Return to M12](../README.md)

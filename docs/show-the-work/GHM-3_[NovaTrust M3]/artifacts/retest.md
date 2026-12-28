# Access retest · Separate two-account sample

**Decision — One condition cleared in the simulation. The administrative approval exception remains open.**

This [three-row CSV](access.csv) tests two directory accounts before and after a simulated change. It belongs to the customer assurance example. It is separate from the [quarterly packets](packets.md). Account numbers are local to each dataset.

| Evidence | Test | Before | After | Interpretation |
|---|---|---|---|---|
| E11 | Former operator P012 · A01 enabled | Fail | Pass | The simulation disabled the account. |
| E12 | Security engineer P005 · A02 approved | Fail | Fail | Authorization remains unsupported. |
| E16 | Security engineer P005 · A02 uses multifactor authentication | Pass | Pass | Strong authentication does not establish entitlement. |

In the CSV, Before and After hold observed values. Finding and Retest hold control outcomes. For E11, a false value after the change is the desired result because it means the account is disabled.

The simulation changes no real account. None of the four [quarterly exceptions](findings.md) can be closed using these rows.

[Return to the case study](../README.md)

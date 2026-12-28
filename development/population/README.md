# Testing synthetic devices and deployment paths

An assurance reviewer can distinguish missing observations from failed
checks and inspect a fictional departure. Use a Python 3.12 Linux environment
with the project installed. From the repository root run

```sh
python -m unittest discover -s tests -p test_population.py -v
python -m development.population.benchmark
```

The [blueprint](../../docs/scenario/003A-enterprise-blueprint.md) and
[identity generator](../../src/novatrust/identity.py) supply the baseline.
No provider is contacted. This exercise stays outside the installed package.
The assessment clock is fixed by the identity contract. The generator
accepts its explicit seed and independent device and workload multipliers.
Only the approved blueprint and clock are supported. Treat inputs as
trusted synthetic records. Validate external sources separately.

## Population and exclusions

S1 adds one workload per repository, with an illustrative graph of 17
resource types in each of two regions. All nine accounts are represented.
Only the production account has detailed resources. Edges are dependency
examples, not network reachability. Device versions and observations are
synthetic assumptions. S2 and S3 scale devices and workloads by 10 and 100.
People, authorizations, repositories and account anchors remain fixed.
The projections do not model every enterprise service.

Count each distinct subject and predicate once. Each device has five
observation checks and two assignment checks. Exclude unassigned spares
from assignment tests. Every resource has a monitoring test. Route
public-facing types to human review for private access. Separate grant
principal, scope, interval and cutoff checks from approval request and
approver checks. A resolved foreign key alone cannot establish permission.
The clean S1 denominator is 2,370 device checks, 720 resource checks,
3,576 grant checks and 1,826 approval checks. No claim of framework coverage.

## Read the output

The first line identifies inputs. Each profile has one warmup, five
measurements, counts, digests and ranges. Times are seconds. Peak KiB is
the Linux process high-water mark through the sample. Total includes
fixture creation, indexing, checks and summary serialization. Hashing is
outside the timed interval. The benchmark child limits itself to 1 GiB
address space and 240 CPU seconds. Stop on a nonzero exit. S0 evaluates
the ten legacy control slots directly.

The separate exposure check is restricted to a named employee identity
and one supplied session. It requires linked federation, membership,
a protected branch, independent environment approval and matching
repository, subject, audience, issuer, role, action and production target.
Incomplete links produce UNKNOWN. In the departure test either a retained
session or an enabled account keeps the failure open. A PASS on this path
does not clear other credentials. No approvals or revocations are executed.

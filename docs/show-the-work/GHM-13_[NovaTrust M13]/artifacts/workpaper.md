# M13 · Who can administer both sides of a deployment?

An assurance analyst needs to identify people who can change source and
administer a cloud environment. Run the [offline report](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/joins.py)
from the repository root with project dependencies installed.

```sh
PYTHONPATH=src python -m novatrust.joins
PYTHONPATH=src python -m unittest discover -s tests -p test_joins.py
```

## Data model

The [source projections](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/source-joins.json)
are fictional. Each has a declared count and the reference cutoff.
The report retains the keys below so reviewers can trace results.

| Entity | Key | Join |
|---|---|---|
| HR person | Employee ID | [Reference people](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/orion.json) supply employment status |
| Directory account | Subject | Multiple subjects can point to the same employee |
| GitHub membership | Repository and login | Each login resolves to a single directory subject |
| AWS grant | Account and principal | Principal identifiers are local to that account |
| Asset | Provider and repository or account | Identical names in different providers stay separate |

All grants represent standing access. For each grant, check whether its
owner resolves, the employee is active and the directory account is
enabled. For administrators also check MFA and whether the employee
holds administration in both providers. This last rule is a proposed
separation policy. An unidentified administrator in the opposite provider
prevents clearance unless a violation is already known.

## Reconcile source versions

The CLI checks a [fixture manifest](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/source-joins-manifest.json)
before scoring. Reassigning an account can hide a conflict without changing
the row count. Sort each source by its key above and hash the compact JSON
array of source name and complete projection with object keys sorted. The
HR projection contains the people map. Reordering rows preserves the hashes.

Library callers may omit expected for exploratory runs. The report marks
those runs with manifest_checked set to false. Keep the manifest revision
separately for comparison. Replacing both inputs and manifest defeats this
check. The fixture hashes establish no independent source authenticity.

## Review the exceptions

Six grants on four assets produce 24 applicable results. Five fail and
three are unknown. Ask the identity owner to investigate U9 and obtain
U3's MFA evidence. Review U2's retained membership despite departure.
Escalate P005's two administrative grants together. A disabled directory
account alone cannot establish revocation at the provider.

## What I would do differently in production

Source owners should reconcile pagination, timestamp and effective access
against independent totals before each join. Preserve immutable exports
under restricted access and track identity changes over time. This costs
additional storage but prevents a reassigned identifier from rewriting
the history of a decision.

## Lessons learned

U1 and U4 both resolve to P005. Joining on directory subject alone misses
the cross-provider conflict. The [tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_joins.py) pin
the exact exceptions and reject duplicate grants and contradictory login
bindings. Delivery and verification are partial. Live ingestion, a database,
an interactive dashboard and shipping remain outstanding.

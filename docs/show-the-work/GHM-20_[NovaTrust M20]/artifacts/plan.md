# M20 · Reconcile a fictional tenant security plan

An assurance reviewer compares eight system security plan (SSP) statements
with a [synthetic configuration export](https://github.com/richard-dor/novatrust/blob/faed6658f95839c4495d09c7ed121de2fc6df20d/development/enclave/export.json) dated December 15,
2026. Resource identities, assignments and settings illustrate a declarative
export. These fields are original exercise projections. No tenant was
queried or configured. This development example cannot establish CMMC
readiness, GCC High use or operating effectiveness.

## Reproduce the workpaper

From the checkout root with project dependencies installed, run

```sh
PYTHONPATH=src python -m development.enclave.reconcile
PYTHONPATH=src python -m unittest discover -s tests -p test_enclave.py
```

The [comparison](https://github.com/richard-dor/novatrust/blob/faed6658f95839c4495d09c7ed121de2fc6df20d/development/enclave/reconcile.py) reports the resource, property, target,
observation and disposition. It hashes the sorted compact JSON projection.
A digest alone cannot authenticate the source. Resource identity and type
must match. A disabled policy, reporting mode or changed assignment fails
the declared configuration. Missing resources and null settings leave
evidence gaps. The design assumes a single effective policy per resource.
Each row includes the expected and observed scope and enforcement mode.
For A4, read lockMinutes alongside requireUnlock. An unlock prompt cannot
protect an unattended device if the automatic lock is disabled. Missing
resources leave both observed policy fields null.

## Fictional SSP excerpt and evidence map

The last column suggests assessment topics for review against
[NIST SP 800-171A, June 2018](https://doi.org/10.6028/NIST.SP.800-171A).
The candidate IDs below refer only to that historical edition.
NIST withdrew it in May 2024 and published
[SP 800-171A Rev. 3](https://csrc.nist.gov/pubs/sp/800/171/A/r3/final).
The table has not been mapped to Rev. 3.
Exact assessment objectives, edition applicability and external mapping
approval remain outstanding.

ID | Proposed security commitment | Configuration evidence | Candidate
---|---|---|---
A1 | Require compliant devices for staff access | CA01 requireCompliantDevice | 3.1.1
A2 | Block legacy client access for staff | CA01 blockLegacyClients | 3.1.2
A3 | Lock managed devices after at most 15 idle minutes | MD01 lockMinutes | 3.1.10
A4 | Require authentication to unlock managed devices | MD01 requireUnlock | 3.1.10
L1 | Keep tenant audit records for at least 180 days | AU01 retentionDays | 3.3.1
L2 | Record actor identity in tenant audit events | AU01 recordActor | 3.3.2
L3 | Alert on tenant audit collection failure | AU01 alertOnFailure | 3.3.4
L4 | Restrict audit record deletion to designated custodians | AU01 restrictDeletion | 3.3.8

## Gap review

Five settings match. A3 fails at 30 minutes. L4 fails because the export
does not restrict deletion. L3 is unknown. Obtain an alert test and an
effective permissions export before closing either audit item.

Proposed A3 amendment for review by the endpoint owner

> Managed devices must lock within 15 minutes of inactivity. The December
> snapshot shows 30 minutes. Record the deviation as open until a fresh
> assignment export and a timed device test confirm the target.

This wording preserves the target and records the actual discrepancy.
A document edit cannot close the finding.

## What I would do differently in production

Obtain approval for a read-only tenant export. Reconcile Conditional Access
exclusions, Intune assignment groups and actual device behavior before
relying on policy flags. Use a separate reviewer for changes to the plan.
Sampling adds effort but detects conflicts invisible in a single projection.

## Lessons learned

An unlock flag alone can look satisfactory when automatic locking is off.
The [boundary tests](https://github.com/richard-dor/novatrust/blob/faed6658f95839c4495d09c7ed121de2fc6df20d/tests/test_enclave.py) require a working timer
before relying on that flag. Delivery and verification are partial.
Microsoft365DSC collection, objective review and shipping remain open.

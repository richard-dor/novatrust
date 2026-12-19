# NVT-27 · 003C2 workforce and identity snapshots

[Install](../../README.md) with Python 3.12+ and run from the checkout root.
The generator enforces [strict Orion](enterprise-blueprint.md) and the packaged
IAM 0.2, authorization 0.4 and C2 subset of the 0.5 registry. No network or
tenant is required. Run in a trusted private directory with no competing writers.

```sh
python -m pip check
python -m unittest discover -s tests
D=$(mktemp -d)
python -m novatrust.workforce --reference > "$D/reference.json"
python -m novatrust.workforce --schema graph.users
python -m novatrust.workforce --output "$D/a"
python -m novatrust.workforce --verify "$D/a"
PYTHONHASHSEED=42 python -m novatrust.workforce --output "$D/b"
diff -qr "$D/a" "$D/b"
python -m novatrust.workforce --seed 42 --output "$D/c"
sha256sum "$D"/*/manifest.json
```

Existing destinations, traversal and invalid snapshots exit 2. Repeat the
first publication to exercise refusal. Verification requires the generating
seed and rejects missing files, partial coverage, changed metadata and
noncanonical bytes. Staging verifies files before directory rename on the
same filesystem. POSIX permissions 0700/0400 limit accidental modification.
The owner can change files. No WORM, hostile concurrent writer protection,
signature or crash durability is claimed.

## Reconciliation

[Generator](../../src/novatrust/identity.py) · [Checks](../../src/novatrust/identity_validation.py) · [Tests](../../tests/test_workforce.py)

The separate reference command derives inventory constraints from policy
and blueprint without invoking generation. Keep its output outside the
snapshot. The validator independently joins records and checks counts,
then compares against exact replay for remaining deterministic details.
Replay alone cannot detect a shared implementation error. No evaluator
consumes either the reference or these snapshots.

Dataset family | Observed default run and keys
---|---
hr.people and local.teams | 250 active and 25 departed people by person_id. 12 departments, 46 teams, 15 active anchors plus P012. Team IDs resolve to departments and leads
identity.bindings | 370 principal_id to provider_object_id joins. A01 is P012's disabled account. A02 consumes P005's ADM08 slot
graph.users and managers | 340 users including 250 ordinary active, 25 disabled departed, 20 guests, 13 named admin, 2 emergency and 30 service users. 249 active manager edges
graph.service_principals, applications and owners | 30 Application principals, 30 registrations joined on appId, 30 owner edges by object ID. 20 ordinary and 10 agent-associated
graph.groups and group_members | 59 security groups, 750 direct edges. Three each per active ordinary user. No app entitlements from membership
local.au, privilege and custody | 237 ordinary non-admin AU members, 15 privilege slots and four custody relationships
graph.role_definitions, role_eligibility and role_active | Eight built-in identifiers, ten directory eligibilities, two permanent emergency assignments. Zero named activations
local.sponsorship and workload | 20 guest scopes, 60 partitions with job context, review deadline and owner
policy.authorization and local.eligibility | 39 templates and 1,008 eligible person-role pairs before selection
itsm.requests and approvals | 976 requests, 901 single approvals, six double approvals, 69 pending. Join by request_id
app.observed_grants | 894 local grants by principal, system, role and partition. 866 employee, 20 guest and eight agent
graph.app_role_assignments and oauth_grants | Both empty. No compatible resource SP role or delegated OAuth scenario

Each selected [registry](../../src/novatrust/data/identity-contracts.v0.5.json)
dataset and auxiliary collection has a closed records schema accessible by
name. The synthetic envelope pins tenant, source, dataset, snapshot, clock,
scope, complete coverage within that scope, count and hash of the records
array. The manifest hashes whole files. Locators index records by content
digest within dataset and resolve to snapshot ID and JSON pointer.
UTF-8 compact sorted JSON, sorted records, SHA-256 selections and UUIDv5
under DNS with domain and object kind prefixes ensure repeatability.

Two independent runs at 2026-12-15T00:00:00Z with seed 20261216 matched
byte for byte across 29 files. Manifest SHA-256 was
`116e8b55acffd09e288c52183cad73f4d19749423f7453752cdd7089939ade30`.
Seed 42 preserved counts and produced
`468887590cf603afb7ce11f231c6630f15faa9cb44b83d5b67082892591c00c4`.

## C2 remediation and snapshot compatibility

Manifest version `003C2-2` adds two closed local collections to the 0.5
projection family. Regenerate into a new directory to verify this version.
The accepted native registry and IAM and authorization policy bytes remain
unchanged. The [direct reconciliation tests](../../tests/test_identity_reconciliation.py)
disable replay. They exercise AU membership and scope, slot and role joins,
permanent emergency exceptions, employment chronology, ownership, eligibility
windows, and correlated substitutions. Full verification additionally
checks deterministic replay and exact envelope and file bytes.

The [Graph v1.0 user contract](https://learn.microsoft.com/en-us/graph/api/resources/user?view=graph-rest-1.0)
checked against Microsoft's documentation source on 2026-12-19 limits
`employeeId` to 16 characters. For ordinary and departed users the provider
code is E plus 15 hex characters from the SHA-256 of the canonical array
containing the domain string `graph.employeeId` and HR person ID. Generation
rejects any collision. Validation checks all 275 codes against HR through
the binding's person and provider object IDs. The other 65 users have null
codes. HR identifiers and the A01/A02 relationships remain stable.

- `local.scopes` joins each permitted principal-role pair to its exact
  system, responsible owner, action set, scope type and policy boundary.
  There are 964 business partitions, 37 tenant inventory partitions, seven
  audit engagements, 20 guest collaboration spaces and 60 workload partitions.
  The eligibility selector and stable scope key are checked independently
  of observed provisioning. ITSM decisions inherit the scope and allowed
  actions through their unique request. These are synthetic logical limits,
  with no actual records, cloud permissions or online enforcement.
- `local.agents` links ten agent IDs to their workload sponsor, principal,
  system/action tool, partition, job context, validity and request. The
  accountable human owner is the synthetic sponsor. The tool name combines
  the approved system and read action. Eight requests have independent
  resource-owner approvals linked by decision ID. Two pending records carry null approval IDs and disabled principals.
  This is organizational delegation only. No OAuth consent is inferred.

### REV-001-R1 direct checks

Before replay, reconciliation requires exactly one permitted action per
privileged slot. Native named roles may request activation, ADM11–13 may
configure noncredential settings, and ADM14/15 are recovery-only. Each
emergency binding must resolve to an enabled directory user with one custody
edge each to active P004 and P002. P007 remains accountable.

The validator derives each active non-root user's directory manager from
HR and both ordinary account bindings. It checks workload mode and credential
kind against the policy slot and provider class. Legacy service exceptions
use noninteractive credentials. App-only and agent-associated principals
use application credentials. These are classifications only.

## Policy interpretation and open gates

- Existing anchors lead their teams. Otherwise teams of five or more use
  an allocated seat and smaller teams use their department lead. Dates,
  historical assignments, guest sponsor P013 and emergency custodians
  P004/P002 are synthetic choices. P007 remains accountable for emergency
  accounts. No emergency use or authentication evidence is asserted.
- UTC validity is half-open. Baseline direct provisioning records a resource
  owner decision per recipient. Individual requests select the first
  independent candidate by seeded ordering. Owner-beneficiaries remain
  pending. There are 17 such business requests. No alternate delegation
  was inferred. The same rule holds 52 workloads disabled and pending
  (30 service, 20 app-only, two agent). Eight independent agent decisions
  allow only partitioned read actions. No deputy authority or native
  consent is inferred. Review this conservative interpretation before use.
- Named eligibility approvals are external ITSM decisions. ADM05/06 use
  AU-IT-SUPPORT. ADM11–13 stay local. PAW-dependent activation awaits C3
  and authentication evidence. ADM14/15 alone hold permanent emergency GA.
  Template actions express local intent. No transaction authorization,
  actual role capability, control effectiveness or provider enforcement
  follows from these records.

## Provider field review

Checked selected fields and types on 2026-12-18 against Microsoft's
[Graph v1.0 documentation sources](https://github.com/microsoftgraph/microsoft-graph-docs-contrib/tree/main/api-reference/v1.0/resources).
Resource Markdown blob prefixes were user 0443283d, group 031a91b8,
servicePrincipal 421d83be, application 2363df42,
unifiedRoleEligibilityScheduleInstance b6cb25cf,
unifiedRoleAssignmentScheduleInstance eadc0ae2, appRoleAssignment ed9c9fd9
and oAuth2PermissionGrant a3157588. The eight IDs use published
[Entra built-in templates](https://github.com/MicrosoftDocs/entra-docs/blob/main/docs/identity/role-based-access-control/permissions-reference.md)
(blob 7221dbdd) as the synthetic definition keys. Relationship wrappers
and local fields are synthetic. This check covers selected projections
only. Licensing, effective permissions, schedule support, live tenant IDs,
device state and full cross-source normalization remain unverified.

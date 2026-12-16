# NVT-003A — Orion enterprise blueprint

[Canonical S1 JSON](../../src/novatrust/data/orion-enterprise-blueprint.v1.json) · [Validation and review notes](../architecture/enterprise-blueprint.md)

Version 1.2 · 2026-12-16 · Owner: Richard Dor · Commercial operating model approved; configuration validation implemented in 003A.
Authority: BIP-AMD-03 v1.3; BOOT-02/03/04/06; AMD-01/02. Public-safe edition. The linked JSON is the authoritative configuration design input for this increment, not generated data or an implemented schema.

## Operating model

Orion is a fictional privately held digital payments business headquartered in New York, hybrid workforce, processor-hosted checkout and tokenized return assumed; provider/acquirer settles directly to merchants, no intended Orion funds custody or PAN/CVV collection. Merchant onboarding, payment orchestration, settlement reconciliation, risk analytics and customer assurance are the initial business services. Initial US service and EEA prospect only; Legal must determine actual payment boundaries, contractual commitments and regulatory applicability in 003B; EU and state coverage remains a hypothesis. No live resources, real transactions or personal information. Preserve Operation: Customer Trust, existing system owners and IDs. Expanded role mandates and HR reporting apply only to S1 and later profiles; S0 is unchanged. Original character display names are retained separately and excluded from public fixtures. Supporting employees receive original synthetic labels. P008 is CFO; P009 is Legal & Privacy Counsel; P010 is Head of People; P011 remains Product Engineering Lead; P012 remains a former operator. The existing P004→P001 reporting line is verified in the current v2 fixture, not a new decision.

## Approved commercial operating model

Value chain: Marketing → Sales → Customer onboarding → Product & Engineering and Payment Operations → Customer Success (retention, renewals, expansion). The [commercial business model](003A-commercial-business-model.md) defines proposed S1 market, product, payment, customer, financial and service assumptions; the linked JSON holds canonical inputs. Financial and legal assumptions remain subject to review. Commercial organization has 87 employees; Product & Engineering has 95, Corporate IT is separate. All seven executives are included in the 250 headcount.

| Executive | ID | Authority |
|---|---|---|
| CEO | P001 | Strategy, board relations, risk within delegated appetite |
| CTO / Chief Architect | P002 | Product, engineering, production infrastructure, corporate IT |
| CRO | P013 | Sales, marketing, customer success |
| COO | P014 | Payment operations and people operations |
| CFO | P008 | Finance, treasury, accounting |
| CISO / Security Operations Lead | P004 | Operational security and engineering |
| CCRO / second-line Assurance Lead | P006 | Enterprise risk, GRC, regulatory compliance and control oversight |

P009 Legal & Privacy Counsel reports to CEO; P010 Head of People reports to COO; P015 leads Customer Success under CRO. P016 leads Internal Audit, reporting functionally to the Audit Committee and administratively to CEO. Board/committee are governance entities outside the employee manager tree; membership and charter deferred. No executive, including CEO, can accept risk outside delegated authority.

| Department | Active headcount | Accountable lead |
|---|---:|---|
| Executive Office | 2 | P001 |
| Product & Engineering | 95 | P002 |
| Sales & Marketing | 60 | P013 |
| Customer Success | 27 | P015 |
| Payment Operations | 26 | P014 |
| Finance | 10 | P008 |
| Security Operations & Engineering | 9 | P004 |
| Corporate IT | 6 | P007 |
| GRC, Risk & Compliance | 6 | P006 |
| Human Resources | 4 | P010 |
| Legal & Privacy | 3 | P009 |
| Internal Audit | 2 | P016 |
| **Total** | **250** | |

Team allocations (inclusive of executives and anchors) are defined in the JSON. Additional managers and individual contributors must fit these allocations. Every active person except CEO has an active administrative manager; no cycles. Internal Audit has separate functional reporting. P012 is one of 25 departed people; 20 external guests are outside employee counts. Preserve P001–P012 and reserve P013–P016 for the new anchors. P003 and P007 report to P002; P005 reports to P004; P006 reports directly to P001. No implicit privileges from titles.

### Governance boundaries

First line owns and operates controls, including CISO's security engineering and SecOps. Second line under P006 monitors, challenges and tests independently of the operational implementation; GRC engineers may operate NovaTrust but cannot approve their own platform changes or findings without independent review. Third line under P016 independently assesses both lines and NovaTrust, with unrestricted functional access to Audit Committee and no operational control ownership. P003 remains technical custodian of SYS004; P006 owns SYS012 and review policy; P016 owns separate audit workpapers. P009 approves external disclosures; P010 owns HR source; P007 owns directory/device administration. Risk acceptance belongs to delegated business authority, with P001 ultimate executive authority within board appetite.

### Supporting business systems

Preserve SYS001–SYS005. Add SYS006–SYS016: CRM, marketing automation, customer support/onboarding, accounting/billing, HRIS, contract lifecycle, NovaTrust, ITSM, endpoint management, productivity and audit workpapers. These are synthetic source models, not vendor replicas or deployed systems. Corporate IT/production remain technology lanes; shared governance and business owners span both.

## Commercial foundation

See [commercial business model](003A-commercial-business-model.md): 700 active merchant contract accounts, $5.7B eligible annual payment volume, $50M illustrative annual revenue, $45.5M operating cost and $4.5M modeled surplus. Distinguish payment volume, platform subscriptions, variable fees and one-time services. Seven business services BS001–BS007 reference existing systems; business and technical owners remain distinct. C001 and C003 prospects are excluded from active merchant counts; C002 represents an active enterprise account. These are assumptions, not measured results or contractual commitments.

## Corporate IT and production boundaries

Corporate IT: HR authority → Entra directory (users, service users, service principals, agent-associated principals) → group/role assignments → corporate applications and endpoint management. Endpoints include Windows, macOS, Ubuntu, iOS, iPadOS and spare/shared assets. Separate device custodian, assigned person, management and compliance; spare devices may have no assigned person. Directory guests must have sponsor and expiry. Agent-associated principals must have underlying identity type, accountable owner, delegated scope and lifecycle; do not double-count these as ordinary service principals. 370 inventory objects and 340 devices are S1 exact targets. A01/A02 are reserved legacy account IDs, linked to P012/P005; retain legacy two-account sample unchanged. The expanded dataset must explicitly relate these IDs to equivalent directory records; seeded state belongs to 003E rather than the clean blueprint.

Production: nine AWS organization accounts, including management, security, archive, network, shared services, production, staging, development, sandbox. Primary us-east-1; recovery us-west-2. Target payment path customer → DNS/edge/WAF → ALB → private ECS/Fargate workloads → Aurora/SQS/S3; external processor redirect/token return provisional. Model IAM, KMS, CloudTrail, Config, GuardDuty, Security Hub, Inspector, Secrets Manager and Backup resource relationships. 12 synthetic GitHub repos, not real repositories. Developer person → Entra identity → GitHub membership → repo role → workflow/environment approval → OIDC trust → AWS role → allowed action/resource. Model repository claims, subject/audience and environment restrictions; membership alone does not imply production deploy authority. Account IDs and resource IDs visibly synthetic; no real ARNs, endpoints, access tokens or provider calls. Evidence-store trust boundary separates contributor from reviewer; no anonymous evidence publication.

## Logical entity and source contract specification

These are required semantic fields and joins, not a finalized executable JSON Schema. 003A implementation defines schemas with required fields, types, enum values and versioning; later increments add provider-specific projections without breaking compatibility. All records carry stable IDs; source envelopes carry schema version, source system, snapshot ID, observed_at (UTC), collection time, completeness declaration and synthetic flag. Unknown values explicit; absent vs null vs false distinct. Raw records and normalized entities separate. Use namespaced IDs for new records, never collide with legacy IDs; avoid display strings as joins.

| Entity | Required attributes and relationships |
|---|---|
| Enterprise / department | enterprise ID, legal/scope hypotheses; department ID, accountable lead, allocation |
| Person / HR record | person ID, employment state and dates, department, manager, source ID; optional external sponsor |
| Directory identity | ID, provider object type, inventory class, status, person OR accountable owner, lifecycle, source key; agent delegation where applicable |
| Device | ID, OS family/version, custodian, optional assignee, lifecycle, management state, encryption/patch/EDR observations, last check-in |
| Entitlement | ID, principal, target, role/actions, grant source, approval ID, validity, state; explicit scope |
| Approval | ID, requester, independent approver, decision, scope, timestamp, expiry, evidence |
| Business service / system | ID, owner, lane, dependencies, data categories, environment, scope hypothesis |
| Cloud account / resource | account ID, OU; resource ID, type, region, account, service, owner, relationships, configuration snapshot |
| Repo / workflow / trust | repo ID, owner, branch/rule metadata; workflow ID, repo, environment, permission scope; trust ID, issuer/audience/subject, AWS role ID |
| Control / applicability | control ID, objective, version, owner, scope, mapping provenance, applicability decision; 003B owns detailed contract |
| Evidence / execution / finding | IDs, source, subject, test/control, timestamp, snapshot/hash when appropriate, disposition; 003E/F own detailed contract |
| Risk / human decision | scenario, linked findings, accountable owner, rationale, authority, scope, expiry, review trigger; 003E/F own detailed contract |

Source namespaces: HRIS, Entra, M365, endpoint-management, GitHub, AWS, provider-assurance, governance, CRM, marketing, customer-support, finance, contracts, ITSM and audit. Initial source projections are synthetic, not claims of exact vendor API format. 003C/D pin actual vendor contract versions when adapters are implemented. Cross-source mismatch is assessable, whereas broken required canonical references are invalid input; never silently repair a source discrepancy. Keep source completeness and freshness explicit. Preserve initial S0 legacy result semantics and add new outcome states only to separate versioned enterprise contracts.

## Generator implementation contract (Codex)

One reusable Python subsystem in existing NovaTrust repo; no network, LLM, DB, UI, live integration or dependency additions without review. Inputs: versioned blueprint, seed, fixed clock, profile and independent scale parameters. Output: deterministic canonical serialization of source snapshots and normalized entities, plus manifest with counts, schema/generator version, input digest, output digests and explicit limitations. Do not promise identical bytes across unpinned runtime versions. Stable IDs must not depend on names, random iteration order or clock. S2/S3 scale eligible populations coherently, not executive anchors or control catalog blindly. Generator and defect injection are separate stages; ground truth not an evaluation input. No hardcoded Orion persona names in reusable logic.

003A implementation scope: integrate amendment and blueprint, implement blueprint schema and validator, establish regression tests and documentation. Do not implement 003B–F, generate full estate, expand evaluator, tag release or change access settings. Proposed paths `docs/decisions/BIP-AMD-03-enterprise-simulation-and-assurance-at-scale.md`, `docs/scenario/enterprise-blueprint.md`, `src/novatrust/simulation/blueprints/orion.v1.json`; inspect existing packaging before selecting schema/module path. Update decision index and cross-references, preserve historical gates. Reconcile public Wave 1 catalog against Jira acceptance as MVP only. Graphviz source+SVG for material topology changes; generic labels only. No private overlay or restricted SCF content in repository or PR.

## Acceptance for 003A

1. Current main reviewed; all 38 legacy tests and baseline/retest outputs unchanged (6/3/1 → 7/2/1, storage BLOCK).
2. Blueprint validation covers exact sums, distinct IDs, anchored roles/relationships, active manager graph, distinct functional audit reporting, department and team membership/counts, seven executive anchors, line-of-defense boundaries, owner references, nine accounts and twelve repositories; negative tests reject count drift, cycles, duplicate/dangling IDs, illegal categories and incompatible schema version. Validate JSON shape and semantic invariants separately.
3. Validate commercial model shape, service IDs/owner/system references, segment/actor links, nonnegative inputs, integer basis-point rates and arithmetic (700 accounts, $5.7B eligible volume, $50M revenue, $45.5M cost); reject invalid or contradictory inputs and avoid treating assumptions as actuals.
4. Public-safe blueprint and architecture docs accurately label proposed population, unresolved legal scope and deferred implementation. No generated records represented as delivered.
5. Canonical links and historical decisions remain intact; new schemas/tests run in existing CI; inspect actual log and test counts. No release tag. PR opened for independent review with changed files, tests, assumptions and blockers.

## Decisions introduced during preparation

Commercial redistribution and expanded executive mandates approved 2026-12-16. New generic anchors P013–P016, team allocations for Payment Operations, Finance, Security and Legal, functional audit reporting identifiers and supporting system IDs are implementation design choices. Existing core system ownership and S0 role semantics are preserved. No additional franchise character assignments were invented. AWS resource counts by type, precise provider schemas, control selection, exact legal applicability, mapping rights, defect rates and performance SLA intentionally remain for later stages. This is a specification, not an implemented generator.


Revision 1.2 (2026-12-16): added commercial model and machine-readable assumptions; staffing, identities, systems and regression scope unchanged.

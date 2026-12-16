# BIP-AMD-03 — Enterprise Simulation and Assurance at Scale

> **Integration record, 2026-12-16.** The maintainer separately authorized
> repository integration and 003A validation. Authorization statements below
> describe the preceding design handoff. See the [implementation boundary](../architecture/enterprise-blueprint.md).
> [BOOT-06](BIP-BOOT-06-mvp-specification.md) · [AMD-01](BIP-AMD-01-outcome-based-release.md)

**Version:** 1.3 · **Date:** 2026-12-16 · **Status:** Maintainer-approved direction; finalized for repository integration; detailed design subject to review
**Decision authority:** Richard Dor, NovaTrust maintainer
**Canonical destination upon approval:** `docs/decisions/BIP-AMD-03-enterprise-simulation-and-assurance-at-scale.md`
**Implementation:** Engineering Execution 003 (003A–003F)
**Predecessors:** BIP-BOOT-02/04/05/06, BIP-AMD-01/02; Wave 1 main commit `ebe506b63ffcf7897db94d1d36bea7ffffaf32fa`.

## 1. Context and decision

The ten-control reference slice establishes deterministic evaluation, not enterprise-scale value. NovaTrust shall evolve into a shared enterprise assurance platform that empirically demonstrates machine-speed evaluation in support of accountable human risk judgment. Orion Dynamics is the synthetic enterprise; NovaTrust is the system under test. Distinguish synthetic evidence, live collected evidence, preventive enforcement, and human approval. None substitutes for another.

Introduce a second, independently versioned enterprise scenario alongside the unchanged reference slice. Schedule its foundation before Wave 2. Preserve M01–M14 scope and all ten original release gates; add the scale-specific gates below. M15–M30 remain unknown until intake. Do not tag v0.1.0 automatically. This amendment expands the engineering target, not the claim of original GHM completion. No UI, database, paid infrastructure, autonomous remediation or live production scanning is authorized. Live self-assurance is a separate bounded follow-on increment requiring approval of access and enforcement changes.

## 2. Target enterprise baseline

All quantities are design targets, not measurements. Synthetic identifiers must be stable and must not identify real people, customers, accounts or resources. Reserve `.example` domains; use deliberately non-routable or unmistakably fictional resource identifiers. Maintain a fixed assessment clock and explicit seed. Existing Wave 1 artifacts remain usable.

| Entity | Target | Modeling rule |
|---|---:|---|
| Active employees | 250 | Distinct people with departments, managers, employment dates and assigned roles |
| Entra directory identity objects | 370 | 250 employee users, 20 guests, 25 departed user records, 15 separate admin users, 30 service users, 20 ordinary application service principals, 10 agent-associated principals; categories mutually exclusive for inventory reporting |
| Endpoints | 340 | 160 Windows, 75 macOS, 25 Ubuntu laptops, 55 iPhones, 15 iPads, 10 spare/shared devices; model device ownership, management, patch/encryption/EDR posture and check-in |
| AWS accounts | 9 | Management, security tooling, log archive, network, shared services, production, staging, development, sandbox |
| GitHub repositories | 12 | Payment API, merchant portal, settlement, risk, AI assistant, cloud foundation, network infrastructure, identity, security policies, shared libraries, data platform, observability |
| Control definitions | 425 | Distinct original Orion objectives or licensed upstream references; no duplicate counting or generated paraphrase of restricted content |
| Authoritative sources | 15 candidates; ≥11 reviewed mapped sources targeted | Record version, source, applicability, relationship semantics, review state and scope. Rights restrictions are a gate, not a reason to fabricate mappings. |

Corporate IT and production infrastructure form separate assurance lanes. Workforce/HR, Entra, M365, endpoint management and corporate SaaS constitute the first. AWS Organizations, GitHub, CI/CD and payment services constitute the second. Shared security, HR, Legal, Risk and independent Assurance govern both. Model explicit cross-lane relationships: workforce federation, GitHub membership, OIDC role trust, workload identities and production entitlements. Agent-associated principals use a declared underlying identity type, owner, purpose, delegated authority and lifecycle, not an invented Entra object type.

AWS topology: primary us-east-1, recovery us-west-2; organizational units for security, infrastructure, workloads and sandbox. Model Route 53, CloudFront, WAF, ALB, private ECS/Fargate application tiers, Aurora, SQS, S3, external payment processor, IAM, KMS, CloudTrail, Config, GuardDuty, Security Hub, Inspector, Secrets Manager and Backup. Declare resource counts by type/account/region after scenario design; do not impose arbitrary volume to inflate benchmarks. No actual AWS resources are provisioned. Model repositories, memberships, branch rules, workflows, OIDC trusts, dependencies, artifacts and environment approvals as synthetic source-shaped records.

## 3. Common control catalog and applicability

Suggested domains and planning allocations (425 total): IAM 45; cloud/infrastructure 45; GRC 35; application/DevSecOps 35; data/privacy 35; endpoint/mobile 30; security operations/incident response 30; logging/monitoring 25; vulnerability/configuration 25; third-party/supply chain 25; continuity/recovery 25; AI security/governance 25; cryptography 20; personnel 15; physical/environmental 10. Select or author controls according to applicability and distinct objectives, not quotas alone.

Candidate sources: ISO/IEC 27001, 27017, 27701, ISO 22301, ISO/IEC 42001, SOC 2 TSC, PCI DSS, NIST CSF 2.0, NIST SP 800-53, NIST AI RMF, GDPR, DORA, EU AI Act, NYDFS 23 NYCRR 500 and Connecticut Data Privacy Act. Verify current source versions and legal scope at implementation. Distinguish mandatory law, contractual commitments, voluntary standards and reference frameworks; never imply all apply merely because Orion handles payments. Record entity, market, licensing, customer commitments, data types, service and AI use case; allow applicable, not applicable and undetermined with rationale and reviewer. NIST reference controls do not imply federal authorization.

SCF is an upstream reference, not NovaTrust-owned content. Pin actual release and checksum, record attribution and license. Official sources: https://securecontrolsframework.com/free-content/scf-download ; https://securecontrolsframework.com/terms-and-conditions ; https://securecontrolsframework.com/commercial-license . SCF uses CC BY-ND 4.0; confirm permitted usage, transformation and distribution before publishing any derived crosswalk or catalog. Do not bundle SCF content, extract and publish mapping tables, or relicense them under MIT absent documented rights clearance. Prefer a user-supplied upstream file processed locally, excluded from version control, subject to terms review; public tests use independently authored synthetic fixtures. If public SCF-based mappings cannot be cleared, publish original controls and independently reviewed permissible references, explicitly label the SCF mapping target outstanding. No fabricated source IDs, inferred equivalence, or claims of SCF compliance. Preserve relationship direction, version and review status.

## 4. Data architecture and evaluation contracts

One modular Python application, versioned JSON contracts, deterministic generators and explicit registries. Separate raw source-shaped records, normalized enterprise entities, control definitions, applicability, implementations, test definitions, evidence, executions, findings, risk scenarios and decisions. Use stable IDs, declared cardinalities, provenance, assessment time, source versions and referential integrity. Include source conflict, freshness, completeness and missingness semantics. No evidence absence or invalid record may yield PASS. Distinguish ERROR (invalid execution), UNKNOWN (insufficient evidence), NOT_APPLICABLE (documented scope), and HUMAN_REVIEW (judgment needed) from PASS/FAIL; preserve legacy three-state results for the reference fixture. Define result aggregation and denominators explicitly; a mapped control is not an implemented or tested control. Do not count repeated executions as distinct controls.

Generate source populations and defect injection separately. Keep truth manifest accessible to the benchmark oracle only; never use truth labels as evaluation inputs. Include clean negatives, conflicting records, stale/missing evidence and defects across corporate and production lanes. Example correlated path: departed employee -> retained Entra/GitHub entitlement -> deployment authority -> production role. Validate each link; report uncertain or broken links without inventing access. Remediation simulation requires explicit authorized scenario action, fresh evidence and reevaluation; preserve previous outputs and findings. Human risk decisions record owner, rationale, scope, evidence, expiry and review trigger; machine findings never automatically accept residual risk.

## Commercial operating model — approved refinement

Orion is a revenue-generating fintech, not a technology lab. The S1 enterprise blueprint v1.2 controls departmental allocations: 95 Product & Engineering, 60 Sales & Marketing, 27 Customer Success, 26 Payment Operations, 10 Finance, 9 Security, 6 Corporate IT, 6 GRC, 4 HR, 3 Legal, 2 Internal Audit and 2 Executive Office (250 total). Seven executives are included in their functions. CRO owns acquisition/retention/expansion; COO owns payment and people operations. CCRO leads second-line oversight independently of operational security; Internal Audit reports functionally to Audit Committee and administratively to CEO. The blueprint defines expanded executive mandates, additional synthetic business systems and a proposed commercial model (US B2B payment orchestration, processor-hosted checkout, no intended custody, 700 merchant accounts and explicitly illustrative annual economics). The commercial specification and JSON hold the detailed assumptions; legal and accounting conclusions remain deferred. S0 is immutable. No implicit authority from role names; Board-approved delegation governs risk decisions.

## 4A. Continuity and generator ownership (controlling clarification)

Preserve BOOT-04's original principal personas, external actors, five system IDs, core reporting relationships and Operation: Customer Trust. The S1 commercial model expands executive mandates and moves HR under COO; S0 remains unchanged. The original internal persona overlay is private until separate rights review; public fixtures retain generic labels and original supporting names. Names never enter evaluation logic, identifiers, email generation or truth labels. Existing P001–P012, SYS001–SYS005 and A01/A02 remain reserved and semantically stable. The expanded scenario is separately versioned; legacy files and outputs remain unchanged. Use the public-safe 003A blueprint as the source contract for the generator; the internal overlay is not a Codex input or public artifact.

Richard is decision authority. Richard and ChatGPT own domain modeling, architectural contracts, independent expected outcomes and acceptance. Codex owns implementation of a reusable, deterministic Python generator and its repository integration, validators, tests and benchmark harness. Do not build a disposable parallel generator in ChatGPT. Codex implements approved specifications in reviewable PRs; ChatGPT independently reviews source, data and execution evidence. A reusable generator accepts versioned enterprise blueprints, explicit seed, assessment clock and independent scale parameters; generation must be deterministic within a pinned generator/runtime contract, not dependent on an LLM, network, live cloud or current wall clock. Keep public configuration, normalized/source-shaped output, and evaluator-independent truth manifest separate. Do not hardcode Orion-specific identities into reusable logic. The current authorization includes the revised commercial operating model and blueprint preparation, not starting generator implementation or merging code.

## 5. Execution sequence and deliverables

| Stage | Deliverable | Exit condition |
|---|---|---|
| 003A | Enterprise operating model, lane topology, entity schemas and source contracts | Reviewed versioned model, stable IDs, explicit assumptions and trust boundaries |
| 003B | Control catalog and applicability/SCF adapter design | 425 distinct control targets; reviewed source/version registry; rights decision and provenance; mapping coverage disclosed |
| 003C | HR, Entra and endpoint generators | Exact target counts and reproducibility; valid joins; seeded defects and clean cases |
| 003D | AWS/GitHub generators and cross-lane relationships | Nine accounts, twelve repos, valid resource inventories and documented synthetic trust chains |
| 003E | Defect oracle and scenario validation | Independent expected results; valid/invalid/unknown/NA and judgment-required cases; cross-source detection and retest |
| 003F | Population-aware evaluator and benchmark harness | Actual benchmark output, measured coverage and accuracy, limitations and reproducible reports |

Proceed in reviewable increments. Foundation must not become an indefinite diversion: deliver the first end-to-end corporate-to-production correlation early, then extend catalog and population depth. Wave 2 M06–M10 and Wave 3 M11–M14 reuse the foundation. UI remains deferred. Live dogfooding follows a separate decision: read-only authorized GitHub API collection against NovaTrust and a real required PR policy check with a negative test in a safe branch; report actual enforcement separately from simulation. No cloud account changes, secrets or unapproved branch settings changes under this amendment.

## 6. Additional empirical acceptance gates

| Gate | Required evidence |
|---|---|
| SG01 Regression | Existing 38 tests pass; legacy ten controls and 6/3/1 -> 7/2/1 outputs unchanged; no broken Wave 1 links |
| SG02 Inventory | Deterministic seed/clock; exact target counts; schema, uniqueness, join and cardinality checks; source snapshots reproducible |
| SG03 Catalog | 425 distinct definitions or references with scope and provenance; ≥11 reviewed mapped sources target; publish separate definition/mapping/implementation/test counts; rights-cleared or explicitly blocked |
| SG04 Evaluation | Population-aware tests across both lanes; unknown/missing/malformed handling; explicit applicability and human-review routing; ≥7,000 actual S1 subject-test executions as a proposed engineering floor, not a result or a coverage proxy; justify applicable test matrix; no artificial repetitions |
| SG05 Accuracy | Independent truth manifest; report TP/FP/FN/TN and precision/recall by defect class; 100% expected detection for explicitly supported deterministic seeded cases and zero false PASS on invalid/missing cases; disclose unsupported classes; no claim of general real-world accuracy |
| SG06 Correlation | At least one end-to-end identity-to-production exposure, evidence path, governed simulated remediation and reevaluation; unresolved independent risks remain visible |
| SG07 Performance | S0 legacy, S1 enterprise, S2 10× and S3 100× eligible populations; scale relationships coherently; report actual subject/test counts, fixture/normalization/evaluation/report latencies, throughput and peak memory; record platform, versions, seed, commit, warmup, at least 5 measured runs, median and range; record resource ceiling or failure explicitly; do not imply unmeasured latency or labor savings |
| SG08 Human governance | Demonstrate review queue, decision record and exception expiry/reopening; evaluate no autonomous acceptance or remediation; preserve original and retest evidence |
| SG09 Consumability | Public entry point, sample reports, reproducible commands, readable diagrams with source, benchmark results and scope limitations; no private/third-party restricted data; TTO/TTC protocol |
| SG10 Authorization | Review results, existing RG01–RG10, rights, dependencies and secret checks; maintainer approves release separately; actual main CI verified |

Performance target is characterization first; set a speed SLA only after the measured baseline. TTO: elapsed time from defined task start to independently verified outcome, report detection and resolution separately. TTC: elapsed time from exposure to a deliverable to correctly answering predefined comprehension questions; test with intended readers and report correctness, time and sample size. No measured human productivity gain without a comparable human baseline including review effort. No inference of risk reduction solely from pass counts.

## 7. Publication, governance and trade-offs

GitHub canonical engineering record per AMD-02; Jira work packages/acceptance; Confluence operational summary with links. Add amendment to decision index, cross-reference BOOT-06/AMD-01, update roadmap and release specification without overwriting history. Reconcile Wave 1 public status against recorded MVP acceptance; distinguish from full GHM completion. Use versioned target diagrams, separate verified views and no unsupported public claims. Maintain no employer data; original code MIT subject to rights review; third-party material separate. Data scale increases runtime, memory and drift risk; deterministic generation, validation, measured limits and small reviewable PRs mitigate. Avoid duplicative source of truth or unnecessary database/graph infrastructure.

## 8. Approval and revision record

| Version | Date | Change | Status |
|---|---|---|---|
| 1.0 | 2026-12-16 | Proposed scale and simulation architecture | Historical proposal |
| 1.1 | 2026-12-16 | Preserve original universe; Codex generator ownership; explicit implementation gate | Superseded locally |
| 1.2 | 2026-12-16 | Approved commercial operating model, executive mandates and three-lines separation | Superseded locally |
| 1.3 | 2026-12-16 | Add commercial business model and scope hypotheses; preserve accepted architecture and gates | Finalized for design review |

Maintainer approved recovery of the original universe, finalization of AMD-03 and preparation of 003A on 2026-12-16. This local artifact records that authorization; repository integration, implementation and release remain separate gates.

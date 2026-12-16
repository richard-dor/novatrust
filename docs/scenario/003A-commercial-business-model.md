# NVT-003A-BM — Orion commercial business model

[Canonical S1 JSON](../../src/novatrust/data/orion-enterprise-blueprint.v1.json) · [Validation and review notes](../architecture/enterprise-blueprint.md)

Version 1.0 · 2026-12-16 · Owner: Richard Dor · Proposed commercial assumptions for design review; no real company or financial actuals.

Authority: BIP-AMD-03 v1.3; 003A enterprise blueprint v1.2. The linked JSON is the canonical machine-readable assumption set; financial tables below are derived from it. Preserve S0 unchanged. All monetary values USD; S1 only.

## Business and market

Orion sells B2B payment orchestration and merchant operations software to US online and omnichannel merchants. It integrates a contracted payment provider rather than operating a bank, acquiring network or custody platform. Customers pay for reliable integration, payment routing/orchestration, unified reporting, settlement reconciliation, operational risk analytics and support. Processor/acquirer charges are direct to merchants; Orion does not intend to hold merchant funds or collect PAN/CVV. This design assumption is not a legal finding or PCI scope determination. One US legal entity LE001, New York headquarters, hybrid workforce; state of incorporation and licensing status unresolved. EEA expansion is a prospect, not an authorized market. No real payment data or transactions.

| Product bundle | Capability | Pricing |
|---|---|---|
| Payment orchestration | Hosted provider redirect, transaction initiation/status, integration API | Platform subscription plus volume fee |
| Merchant operations | Portal, reconciliation, refunds/disputes support and reporting | Included in tier |
| Risk intelligence | Operational risk analytics and alerts; human-reviewed actions | Included in tier |
| Professional services | Integration and onboarding assistance | One-time project fees |

## Annualized S1 unit economics

700 active merchant contract accounts (also treated as annual average for this simplified scenario). An account is not necessarily a merchant outlet or user. Eligible payment volume means captured value net of reversals/refunds for this model; not funds held or Orion revenue. Pricing is hypothetical, not a market benchmark.

| Segment | Accounts | Annual volume/account | Monthly subscription/account | Fee (bps) | Total eligible volume | Annual subscription | Annual volume fee |
|---|---:|---:|---:|---:|---:|---:|---:|
| Growth | 500 | $1.8M | $1,000 | 60 | $0.9B | $6.0M | $5.4M |
| Mid-market | 150 | $12M | $5,000 | 40 | $1.8B | $9.0M | $7.2M |
| Enterprise | 50 | $60M | $20,000 | 25 | $3.0B | $12.0M | $7.5M |
| Total | 700 | — | — | — | $5.7B | $27.0M | $20.1M |

Formula: annual subscription = accounts × monthly subscription × 12; volume fee = eligible volume × basis points / 10,000. Additional one-time professional services $2.9M; total modeled annual revenue $50M. Recurring platform subscription annualized $27M; volume fees are variable and not guaranteed ARR. Provider fees excluded; no double-counting payment volume or included product features. No churn, growth, recognition, cash flow, working capital or tax assumptions.

| Annual operating cost | USD millions |
|---|---:|
| Fully loaded personnel incl. sales compensation (250 × $140k average) | 35.0 |
| Cloud and third-party technology | 4.5 |
| Nonpayroll sales and marketing | 3.0 |
| Facilities, insurance and professional services | 3.0 |
| Total modeled operating cost | 45.5 |
| Illustrative operating surplus before interest, taxes, depreciation and amortization | 4.5 |

Illustrative surplus margin 9%. Not audited EBITDA; accounting classifications, capitalization and cost allocation are unspecified. Revenue per employee $200k. At fixed non-volume revenue and cost, a 10% fall in eligible volume across all tiers reduces annual fee revenue by $2.01M and surplus to $2.49M. Sensitivity is not a forecast. $100 eligible average transaction equivalent yields 57M annual equivalents, ~1.81/s mean over 365 days, ~36/s assumed peak at 20× mean; not authorization attempts, latency, concurrency or measured performance. Workload event generation is later work; don't materialize 57M records just to inflate assurance benchmarks.

## Customer lifecycle and payment flows

C001 is a prospective US mid-market merchant representative (Operation: Customer Trust); positive security readiness is withheld until supported. C002 represents an existing US enterprise account, included within the 50 enterprise accounts. C003 represents an EEA prospect; excluded from the 700 active accounts. Actor IDs identify representatives, not merchant account identifiers. Future generator must link separate merchant, contract and representative records. Commercial leadership P013 is accountable for acquisition, renewal and merchant onboarding outcomes (BS001); P015 is responsible for operational onboarding execution and owns customer success (BS006); P014 owns payment operations; P002 owns technical implementation; P009 owns contract/legal interpretation; P006 owns second-line challenge.

1. Marketing → CRM lead → sales qualification → contract and provider enrollment. Verify merchant eligibility and provider responsibilities; do not imply Orion is the KYC authority unless separately specified.
2. Merchant website initiates payment through Orion API. Orion supplies an opaque session/redirect reference to provider-hosted checkout. The browser submits card details directly to provider.
3. Provider/acquirer processes authorization/capture. Orion receives token, transaction ID and authenticated status via callbacks. Validate signature, freshness, replay/idempotency and transaction-to-merchant binding. Treat browser return as untrusted for settlement status.
4. Provider/acquirer settles funds directly to merchant. Orion reconciles settlement reports to transaction IDs, tracks discrepancies and supports dispute/refund workflow. Refund requests require merchant authorization and controlled provider API calls; provider executes financial movement.
5. Merchant portal provides reporting and support, with tenant-scoped access. Customer Success drives adoption, renewals and expansion; Legal approves nonstandard terms and disclosures. CFO reconciles Orion's own subscription/usage invoices separately from merchant settlement reconciliation.

The card-data boundary is an intended design, not proof. Examine scripts/redirects, logs, backups, support attachments, callbacks, provider assurance and connected/security-impacting systems in 003B/D. No PAN/CVV in generated fixtures; use original synthetic opaque token strings, no real payment credentials.

## Business services and accountability

| ID | Service | Business owner | System references |
|---|---|---|---|
| BS001 | Merchant onboarding and enrollment | P013 | SYS006, SYS008, SYS011, SYS005, SYS001 |
| BS002 | Payment orchestration | P014 | SYS001, SYS003, SYS005 |
| BS003 | Merchant portal and reporting | P002 | SYS001, SYS003, SYS008 |
| BS004 | Settlement reconciliation and disputes support | P014 | SYS001, SYS003, SYS005, SYS009 |
| BS005 | Risk analytics and transaction alerts | P014 | SYS001, SYS003, SYS005 |
| BS006 | Customer support, renewals and expansion | P015 | SYS006, SYS008, SYS011 |
| BS007 | Enterprise assurance and customer trust | P006 | SYS004, SYS012, SYS016, SYS011 |

The system registry retains SYS001–SYS016 and their approved technical owners. Service ownership is separate from technical custody. BS007 includes SYS016 only as an independent audit dependency/interface; CCRO has no authority over audit workpapers. Customer service targets (hypotheses): 99.95% monthly API availability, critical service RTO 4 hours and RPO 15 minutes; define measured service boundary, maintenance, exclusions and reporting before contracts. Recovery targets are not uptime guarantees. No assurance claim is inferred from these targets.

## Regulatory and contractual applicability inputs

- SOC 2: customer trust and evidence obligations; agreed system/criteria/period pending.
- PCI DSS: outsourced processing does not settle scope; assess actual integration and security-impacting systems and validation method.
- EU expansion: GDPR, DORA and EU AI Act are candidates depending on facts, entity, processing, services, role and contractual flow-down. No automatic applicability, exemption or approved EEA launch.
- US state requirements: NYDFS and Connecticut privacy obligations are conditional on entity, licensing, jurisdiction, data and thresholds; legal determination deferred.
- ISO/NIST sources are candidate references, not claims of certification or mandatory legal coverage. 003B owns versioned applicability decisions, review and SCF rights.

Internal AI assistant is read-only decision support with human review; no autonomous payment execution, denial, risk acceptance or remediation. Risk analytics similarly produces signals, not autonomous financial decisions. Define model inventory, data use and actual classification later.

## Assurance scenarios and measures

| Commercial exposure | Observable assurance case |
|---|---|
| Sales promises unsupported security commitment | CRM/contract scope linked to approved evidence and disclosure review |
| Unauthorized refund or merchant cross-tenant access | Entitlement, transaction binding and approval check |
| Provider callback spoofing or replay | Signature/freshness/idempotency verification; negative synthetic cases |
| Settlement mismatch | Reconciliation and independent review, separate from company billing |
| Stale workforce access to merchant or production records | HR–Entra–GitHub–AWS and corporate SaaS join |
| Availability or recovery shortfall | Service targets linked to measured operational evidence, not assumed compliance |
| Unverified customer trust response | Human approval with findings, evidence, limitations and expiry |

Track customer acquisition, retention, expansion, revenue mix, transaction volume, service availability, reconciliation exceptions, control findings and decision latency as separate measures. Do not fabricate actual KPI values, benchmarks or ROI. Generator must preserve commercial relationships and synthetic boundaries; S2/S3 scale eligible asset and identity populations independently, not revenue or customers automatically. 003A validates blueprint inputs; later increments generate estate and evaluate controls.

## Open decisions

Provider selection, exact legal characterization, processor contracts, revenue recognition, merchant population generation, geographic expansion, service-level measurement, board appetite and detailed product architecture remain pending. All design quantities are proposed reference assumptions for maintainer review. No live deployment, SCF ingestion, actual payments, new dependencies or release authorized.

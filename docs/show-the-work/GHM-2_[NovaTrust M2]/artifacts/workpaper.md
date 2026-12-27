# M02 · SOC 2 Readiness Kit

Use this kit to decide what Orion Dynamics can substantiate when customer
C001 asks about payment service security. The assurance lead, service owners
and customer onboarding team can run a kickoff without installing NovaTrust.

**Decision — defer a positive readiness representation.** Three sampled
conditions failed and one lacks evidence. A demonstration fix closes only
the departed-account sample.

[Control and evidence register](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/requests.md) · [CSV](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/requests.csv) · [Test procedures and results](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/workbook.md)

## Organization and provisional boundary

Orion is a fictional payment services company representing 250 staff. Assume
hybrid work, cloud hosting and an external payment processor. P001 owns risk
decisions. P006 reports separately to P001 and coordinates readiness. Legal
(P009) should reconcile customer commitments O1–O3 with the actual service
description before representations are made. See the [sample terms](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/catalog.json).

For planning, follow a payment from the customer browser through a redirect
from SYS001 to SYS005. Assume the processor returns a token and status.
Verify what reaches logs, support tickets, analytics and backups. Consider
workforce identities, configuration, tokens, audit records and assurance
exports sensitive. Validate the flow before finalizing the boundary.

System and owner | Proposed boundary | Evidence to confirm
---|---|---
SYS001 Payments · P002 | Application, processor connection and recovery | Architecture inventory, transport settings, restore record
SYS002 Identity · P007 | Workforce and privileged administration | HR reconciliation, approval records, MFA policy
SYS003 AWS · P002 | Hosting and customer-managed logging | Account inventory, logging scope and retention
SYS004 Evidence storage · P003 | Restricted collection and review | Encryption, effective permissions and reviewer access
SYS005 Processor · P002 | Include vendor oversight and interface. Provisionally exclude provider internals | Service report, period coverage, exceptions and customer responsibilities

Confirm hosting provider dependencies as well. Obtain subservice descriptions
and document which controls Orion must operate. Revisit exclusions if Orion
can change payment scripts or receive card data. Customer endpoint management
is outside the proposed service boundary. HR and Legal remain supporting
processes where their work affects the service.

## Candidate criteria and readiness assessment

Start with the Security common criteria. These original planning notes group
candidate references by concern. Confirm applicability with the assessor.
Availability, confidentiality, processing integrity and privacy require
separate scope decisions based on commitments.

Concern | Candidate references | Baseline interpretation
---|---|---
Access lifecycle and strong authentication | CC6.1, CC6.2, CC6.3 | CTL01 and CTL02 fail. CTL06 passes for one account
Storage and transmission | CC6.1, CC6.6, CC6.7 | CTL03 and CTL07 pass. CTL04 exposes public access despite encryption
Detection and recovery | CC7.2, CC7.5 | CTL05 and CTL09 pass. CTL10 is unknown. Logging alone cannot show retention
Provider oversight | CC9.2 | CTL08 passes an attestation check. Confirm review scope and resolve pending evidence review

Use the Baseline rows in the register. Join each control to the workbook
for its objective and procedure. Request evidence of governance, communication,
risk assessment, monitoring, change approval and incident response separately.
No conclusion follows for unsampled criteria, the wider population or any
operating period from the six passing observations on 15 December 2026.

## Original policy baseline for discussion

These proposed rules require management approval. They do not describe
verified Orion practice.

- **Identity.** P010 alerts P007 before departure. P007 disables accounts
  by the effective departure time and records completion. Require documented
  manager and system owner approval before privileged grants, MFA at use and
  quarterly recertification. P006 samples grants and revocations independently.
- **Information handling.** P003 restricts evidence to named reviewers,
  prohibits public grants and requires encryption at rest. P002 requires
  encrypted processor connections. Recheck effective access after changes.
- **Monitoring and recovery.** P004 reviews security alerts daily and escalates
  suspected exposure immediately. P002 enables audit events, obtains a Legal
  retention schedule, checks retrieval monthly and records quarterly restore
  drills against agreed service objectives.
- **Suppliers and deviations.** P002 reviews provider assurance annually
  and on material changes. Record gaps, compensating controls and action dates.
  P001 documents any risk acceptance with expiry. P006 tracks exceptions
  through retest and escalates expired decisions. Preserve the original finding.

## Remediation roadmap

Priority and proposed date | Accountable owner | Exit evidence for P006
---|---|---
Immediate, before further evidence sharing | P003 with P004 | Restrict SYS004, assess past disclosure, collect effective policy and retest E14
Immediate, before access sign-off | P007 | Disable A01, contain A02 privilege, export E11 and E12 with independent authorization
Within 7 days of kickoff | P002 with P009 | Agree retention, retrieve dated logs for E20 and demonstrate coverage
Within 14 days | P006 with service owners | Reconcile full populations, review provider coverage, record missing criteria and assign owners
Before customer representation | P001 | Review residual risks, unresolved exceptions, approved boundary and independent retest record

## Customer kickoff briefing

**Opening statement.** We are assessing access, storage and monitoring for
the payment service. Our sample identified access and storage gaps. We will
share a dated remediation summary through an agreed restricted channel.
The exercise provides no audit opinion or certification.

**30-minute agenda.** Spend five minutes agreeing the service, customer use
and decision date. Spend ten on the processor boundary, required categories
and assessment period. Spend ten discussing redacted evidence, unresolved
findings and owner deadlines. Reserve five for decisions and the next review.

**Decisions to capture.** Ask C001 which commitments are mandatory, who may
receive evidence and what period must be covered. P006 records scope,
open questions, due dates and the follow-up meeting. P009 approves disclosures.
Withhold raw account and configuration exports from the briefing.

## Alignment and verification

This integrated interpretation of GHM readiness reuses the NovaTrust
[ITGC](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M01.md), [access](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M03.md), [PBC](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M04.md) and [risk](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M05.md) artifacts.
It supplies an original planning kit and a synthetic point-in-time assessment.
Original assignment acceptance, complete criteria coverage and operating
effectiveness remain unverified. After [installation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/README.md), run
`novatrust` and compare the ten results to the register by control ID.
[Checks and limits](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/verification.md) · [Catalog](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/README.md)

[Separate 40-person SaaS readiness exercise](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/saas/README.md)

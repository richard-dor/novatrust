# M02 · Security readiness for a scheduling service

Shift Orchard is a fictional team of 40 people. Engineering employs 20,
support 8, sales 6, operations 4 and leadership 2. Customers upload staff
names and shift preferences. The service stores rosters and sends email
notifications. The sales lead needs a defensible answer before a renewal.

**Target Type 1 first.** Management can evaluate the description and design
of controls as of day 30. There is no period of operating evidence to support
Type 2. If the customer requires operating effectiveness, disclose the gap,
negotiate a period with an independent auditor and retain populations from
day one. No report has been issued.

Scope covers Security for the application, API, production accounts, roster
database, backups, deployment pipeline, staff identity and support console.
The email and hosting providers operate outside the proposed boundary.
Evaluate their reports, carve-outs and customer obligations before agreeing
that treatment. Corporate payroll is excluded unless it provides identity
data used in scope. Confirm these assumptions with the auditor.

## Proposed policy register

These ten policies apply to production and supporting access from approval.
The security lead reviews them annually and after material incidents.
Record deviations with affected IDs, risk, compensating control, responsible
owner and expiry. Require director approval before reliance, then retest at
expiry. Escalate breaches immediately to the security lead. Store originals
in a restricted audit folder. Share only reviewed, redacted copies.

Policy | Control | Candidate | Accountable owner | Required action | Evidence
---|---|---|---|---|---
Exit | CTL01 | CC6.2 | Operations | Disable interactive sessions and keys at separation and reconcile the roster daily | Departure list and timed revocations
Privilege | CTL02 | CC6.3 | Engineering | Require a second approver before admin grants and revoke temporary roles within eight hours | Grant tickets and role history
Encryption | CTL03 | CC6.1 | Platform | Encrypt every roster store and backup before first write and check daily | Key associations and store list
Sharing | CTL04 | CC6.6 | Platform | Deny anonymous storage access at creation and review effective permissions weekly | Access export and denial test
Logging | CTL05 | CC7.2 | Security | Capture production administrative changes and investigate missing delivery within one hour | Delivery checks and incident log
Authentication | CTL06 | CC6.1 | Operations | Require strong second factors for every administrator and check enrollment daily | Enrollment list and denied login
Transport | CTL07 | CC6.7 | Engineering | Enforce TLS 1.2 or newer on customer endpoints and retest after deployment | Listener export and protocol test
Suppliers | CTL08 | CC9.2 | Operations | Review hosting and email assurance before onboarding and annually, assigning each customer obligation | Supplier assessment and obligation list
Recovery | CTL09 | CC7.5 | Platform | Restore an isolated roster quarterly and reconcile counts within four hours | Restore timeline and reconciliation
Retention | CTL10 | CC7.2 | Security | Keep audit events for 180 days and verify the oldest retrievable day monthly | Lifecycle configuration and dated query

Use the [30-day tracker](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/saas/tracker.csv) and [kickoff slides](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/saas/kickoff.md) with
[speaker notes](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/saas/notes.md).
Control IDs reuse the [reference register](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/requests.md) as
design prompts. Orion observations cannot substantiate Shift Orchard.

## What I would do differently in production

Have the security lead verify each system boundary against real data flows.
An auditor should challenge coverage before expensive collection begins.
Sample contractor exits and emergency grants to expose hidden dependencies.

## Lessons learned

CTL05 and CTL10 share a candidate criterion but need different evidence.
A delivery alert cannot establish retention. Run
`python -m unittest discover -s tests -p test_readiness.py` from the root
to check mappings and the 30-day sequence. Content and verification are
partial. Policy approval, recording, audit and shipping are outstanding.

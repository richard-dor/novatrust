# Security policy register for approval

**Shift Orchard · Proposed security baseline · Management approval outstanding**

The proposed boundary covers the scheduling application, application programming interface, production accounts, roster database, backups, deployment pipeline, workforce identity and support console. Review hosting and email provider responsibilities separately. Reconsider payroll if it supplies workforce identity data.

## Decisions for management

Approve each control owner and confirm that the proposed time limits are achievable. The customer’s deadlines and the company’s operating capacity must be reconciled before adoption. The candidate references below guide discussion with the auditor.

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

## Exceptions and oversight

The security lead should review the register annually and after material incidents. Record any deviation with its scope, risk, compensating action, owner and expiry. Obtain director approval, then retest at expiry. Escalate a breach immediately. Keep original records in controlled storage and disclose only reviewed, redacted copies.

Approval record — accountable director, decision, effective date and next review date remain open.

[Return to M02](../README.md)

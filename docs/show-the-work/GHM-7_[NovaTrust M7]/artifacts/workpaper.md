# Checkout scope and evidence collection plan

**Decision pending.** The bookshop can prepare a joint evidence request while the acquirer confirms the appropriate payment assessment. Keep all systems that can change the payment destination under review.

## Follow an order

The merchant application (SYS001) runs on SYS003. It sends the buyer’s browser to the payment provider (SYS005), where the buyer enters card details. The browser returns an opaque order reference. The merchant relies on an authenticated callback from the provider to confirm payment. A return URL alone cannot establish that the buyer paid.

| Boundary | Reason to examine | Evidence before exclusion |
|---|---|---|
| SYS005 provider cardholder data environment (CDE) | Handles card details | Current service-specific validation and responsibility split |
| SYS001 and SYS003 | Redirect, DNS, deployment and callback changes could redirect customers | Review change approvals, destination restrictions, scripts and callback validation |
| SYS002 | Administrators can change checkout | Trace privileged paths, session controls and identity recovery |
| SYS004 and backups | Logs may copy sensitive parameters | Check redaction before storage and inspect a restored synthetic sample |
| Office network | Assumed isolated from administration | Inspect routing and identity paths and verify separation in an approved lab |

## Confirm the assessment route

For this fictional web channel, investigate Self-Assessment Questionnaire (SAQ) A first. Confirm the full redirect, provider validation and absence of card data in merchant systems. If the merchant supplies payment form elements or controls submission, revisit SAQ A-EP. If merchant systems receive card details, reopen the boundary and discuss SAQ D or the required alternative with the acquirer.

## Coordinate the two reviews

These candidate references pair Payment Card Industry Data Security Standard (PCI DSS) and System and Organization Controls 2 (SOC 2) requests. Before combining collections, both reviewers must agree on the population, period and evidence source.

Control | PCI | SOC 2 | Collection plan | Rationale
---|---|---|---|---
CTL01 | 8.2 | CC6.2 | Shared | Same checkout departure roster and revocation events
CTL02 | 7.2 | CC6.3 | Shared | Same privileged grant population and approvals
CTL05 | 10.2 | CC7.2 | Separate | Provider payment events differ from merchant monitoring alerts
CTL06 | 8.4 | CC6.1 | Separate | Provider access paths differ from workforce factor enrollment
CTL07 | 4.2 | CC6.7 | Separate | Card transmission terminates at the provider, merchant TLS covers order traffic
CTL08 | 12.8 | CC9.2 | Shared | Same provider inventory and responsibility review

Three shared collections plus six separate ones would reduce twelve requests to nine. The projected 25% reduction concerns collection effort measured in requests. Each assessor retains responsibility for the conclusion. Record the source, period, approval and any exclusions with each collection.

[Return to M07](../README.md)

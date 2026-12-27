# M07 · Which checkout systems need review?

A fictional bookshop uses Orion for online orders. The merchant security
lead needs to scope a renewal without asking two audit teams to collect the
same records twice. This scenario supplements the [reference payment
flow](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/engineering/nvt-5.md). It covers web sales only.

## Trace a purchase

```mermaid
flowchart LR
    B[Buyer browser] -->|basket| O[SYS001 merchant on SYS003]
    O -->|redirect to approved host| B
    B -->|card details on provider page| P[SYS005 provider CDE]
    P -->|opaque order reference| B
    B -->|return reference| O
    P -->|authenticated status callback| O
    I[SYS002 workforce identity] -->|administration| O
    O -->|redacted events| L[SYS004 evidence storage]
```

Assume the provider alone hosts and processes card entry. The merchant
cannot reverse the reference into a card number. Treat browser returns
as untrusted. Bind payment status to the order, amount and authenticated
provider notification and reject duplicate events. No payment data is
needed to run this exercise.

| Boundary | Reason to examine | Evidence before exclusion |
|---|---|---|
| SYS005 provider cardholder data environment (CDE) | Handles card details | Current service-specific validation and responsibility split |
| SYS001 and SYS003 | Redirect, DNS, deployment and callback changes could redirect customers | Review change approvals, destination restrictions, scripts and callback validation |
| SYS002 | Administrators can change checkout | Trace privileged paths, session controls and identity recovery |
| SYS004 and backups | Logs may copy sensitive parameters | Check redaction before storage and inspect a restored synthetic sample |
| Office network | Assumed isolated from administration | Inspect routing and identity paths and verify separation in an approved lab |

Keep the merchant systems under review until these checks establish
the boundary. A subnet label alone cannot establish isolation.

## Questionnaire decision

Evaluate SAQ A first given full redirection, outsourced payment processing
and the assumption that merchant systems never receive electronic card
details. Obtain the provider validation, confirm all applicable eligibility
conditions for the actual channel and ask the acquirer to confirm the form.
If the merchant serves payment form elements or controls submission, reassess
SAQ A-EP eligibility. If card data reaches merchant systems, reopen scope
and assess SAQ D or the required assessment route with the acquirer.
No eligibility decision has been made.

## Evidence collection comparison

These candidate PCI DSS 4.0.1 and SOC 2 identifiers come from the
[local catalog](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/catalog.json). Confirm the
applicable editions and scope with each reviewer. A broad comparison
does not make every row a requirement for the chosen questionnaire.

Control | PCI | SOC 2 | Collection plan | Rationale
---|---|---|---|---
CTL01 | 8.2 | CC6.2 | Shared | Same checkout departure roster and revocation events
CTL02 | 7.2 | CC6.3 | Shared | Same privileged grant population and approvals
CTL05 | 10.2 | CC7.2 | Separate | Provider payment events differ from merchant monitoring alerts
CTL06 | 8.4 | CC6.1 | Separate | Provider access paths differ from workforce factor enrollment
CTL07 | 4.2 | CC6.7 | Separate | Card transmission terminates at the provider, merchant TLS covers order traffic
CTL08 | 12.8 | CC9.2 | Shared | Same provider inventory and responsibility review

Six pairs imply twelve proposed asks. With identical period, population,
permissions and integrity checks, three pairs could share one collection
each. That leaves nine collections, a potential reduction of 25%. Actual
verified reuse is zero. Keep both conclusions independent and split any
pair whose evidence boundaries differ.

## What I would do differently in production

Have payments engineering demonstrate the redirect and event handling in
a controlled test environment. Independent assessors should recheck scope
after provider or script changes. The extra review delays reuse but reduces
the risk of overlooking a new card entry path.

## Lessons learned

The same transport control ID points to two different traffic paths.
Counting matched IDs would double the projected saving. Run
`PYTHONPATH=src python -m unittest discover -s tests -p test_checkout.py`
from the repository root to check references and arithmetic. Delivery
and verification are partial. Mapping review, applicability and shipping
remain open.

Reference pointers for review include the
[PCI SSC document library](https://www.pcisecuritystandards.org/document_library/)
and [AICPA & CIMA’s 2017 Trust Services Criteria (points of focus revised in 2022)](https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022).

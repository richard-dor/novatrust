# M08 · Sales guide to security terms

A fictional customer asks Orion to accept a security addendum before
renewal. Use this exercise to identify commitments the service can support.
All language below is original training material. No outside agreement was
copied or reviewed. These are proposed positions without legal approval.

## Triage during a renewal

1. Record the clause ID, service, data categories, affected providers,
   deadline and customer wording in the restricted deal record.
2. Ask the named owner for evidence of delivery. Use the opening position
   only after confirmation. Any fallback needs the named owner's written
   approval and counsel review. A stop condition pauses negotiation of that
   term until counsel and the owner agree on a replacement.
3. Compare the final revision against the decision record. Escalate any
   changed term again. Only an authorized signatory can bind the company.

Suggested reply when scope is uncertain

> We can explain our controls and review the requested evidence with you.
> Please identify the service, records and time period you need covered.
> Our service owner and counsel will confirm what we can commit to in writing.

## Negotiating positions

ID | Term | Opening position | Fallback | Stop condition | Approval owner
---|---|---|---|---|---
S01 | Access removal | Disable at recorded departure | Shorter customer deadline after validated notice | Removal before we receive notice | Identity lead
S02 | Admin rights | Require named accounts and recorded grants | Quarterly grant attestations in addition | Shared administrator accounts | Security lead
S03 | Storage | Limit access to authorized service roles | Dedicated storage after architecture review | Public customer exports | Platform lead
S04 | Transfer | Protect supported endpoints in transit | Pin an agreed protocol floor after testing | Plaintext transfer | Engineering lead
S05 | Processor scope | List responsibilities by service | Supply provider reports where permitted | Guarantee a provider's internal operations | Vendor lead
S06 | Audit history | Agree retention by event class | Extend named logs after cost and deletion review | Indefinite retention of every event | Records lead
S07 | Recovery | Document targets by service tier | Test a shorter target before committing | Guarantee zero data loss for every outage | Resilience lead
S08 | Incident notice | Notify promptly after confirming customer impact | Earlier preliminary alert on credible impact | Promise complete findings at initial detection | Incident lead
S09 | Audit access | Share independent reports under confidentiality | Supervised inspection for material gaps | Unrestricted access to other tenants | Assurance lead
S10 | Testing | Supply a scoped assessment summary | Schedule isolated testing with rules of engagement | Unannounced production testing | Security lead
S11 | Deletion | Delete active copies on agreed exit schedule | Accelerate verified deletion of named datasets | Override a binding preservation hold | Privacy lead
S12 | Data location | List processing regions and support paths | Restrict a named workload after validation | Assert unverified locality for all providers | Architecture lead
S13 | Subprocessors | Give notice of material changes | Offer an objection process with a defined window | Customer veto over unrelated services | Vendor lead
S14 | Liability | Use negotiated aggregate limits | Request a separate capped security limit | Unlimited liability without risk review | Finance lead
S15 | Assurance claims | Describe current scope and period exactly | Provide an approved remediation update | Assert certification without evidence | Assurance lead

The [reference obligations](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/catalog.json) inform
S01–S02 (O1), S03–S05 (O2) and S06–S07 (O3). Their existing dispositions
apply only to that catalog. S08–S15 are additional exercise scenarios.
Counsel must check statutory duties and conflicting notification clocks
before accepting any timetable.

## Redline exercise · fictional customer draft

**S06 and S09**

Orion shall ~~retain all logs forever and give the customer direct access
on demand~~ **retain the event classes for the periods in the signed
schedule and provide redacted records through a supervised review**.

Unbounded storage conflicts with deletion schedules. Direct console access
could expose other tenants. Obtain a retention export, confirm isolation
with the assurance lead and attach the agreed schedule before signature.

**S07 and S08**

Orion shall ~~guarantee immediate restoration and a final incident report
within one hour of any alert~~ **follow the tested recovery objectives
in the service schedule, issue initial notices within the applicable
notification deadlines and provide a root cause report after investigation**.

An alert may precede any evidence of impact. Separate the initial notice
from the final analysis. Request drill results and a notice matrix from
both owners. Do not sign with missing schedules.

## What I would do differently in production

Counsel should bind each approval to the contract revision, jurisdiction
and expiry. Restrict customer drafts and scan the signed copy for changes.
This adds review time but catches a fallback copied into an unrelated deal.

## Lessons learned

O3 combines retention and recovery. Splitting them makes two different
evidence owners visible. Run
`python -m unittest discover -s tests -p test_playbook.py` from the root
to check coverage and references. Delivery and verification are partial.
Review against an authorized public sample, counsel approval and shipping
remain outstanding.

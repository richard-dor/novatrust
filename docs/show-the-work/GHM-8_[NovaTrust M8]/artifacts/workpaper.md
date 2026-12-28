# Security terms negotiation playbook

**Decision for the deal team.** Keep the renewal open until the service owner substantiates the commitments and Legal approves the final language. The positions below apply to a fictional customer negotiation.

## Route a proposed change

Sales records the customer’s wording, service, deadline and commercial impact. The named owner compares the request with the service’s documented capability. If the opening position is rejected, check the fallback with the owner. A stop condition suspends negotiation of that term until Legal and the accountable risk owner resolve it.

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

## Two proposed redlines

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

## Record the agreement

For each negotiated term retain the clause ID, original request, final text, evidence link, approver, decision date and next review date. Assign each continuing obligation to a service owner and schedule a review before renewal. Both examples remain proposals.

[Return to M08](../README.md)

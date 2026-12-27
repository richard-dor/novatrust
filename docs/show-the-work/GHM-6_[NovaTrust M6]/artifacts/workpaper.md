# M06 · Cyber underwriting decision memo

## 1 · Decision and loss scenarios

**Defer favorable renewal terms for fictional Orion Dynamics.** Reconsider
after the identity, storage and investigation conditions below are independently
verified. The December 15, 2026 [workbook](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/workbook.md) and
[risk register](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/risks.md) are synthetic. This exercise provides
no estimate of insured loss, no quotation and no public issuer assessment.

### What the sample establishes

| Risk | Dated sample | Interpretation |
|---|---|---|
| R1 | CTL01 FAIL E11, CTL02 FAIL E12, CTL06 PASS E16 | Privileged MFA cannot establish approval |
| R2 | CTL03 PASS E13, CTL04 FAIL E14 | Encryption coexists with an exposed read path |
| R3 | CTL05 PASS E15, CTL10 UNKNOWN E20 | Event capture leaves the historical retrieval window unresolved |
| R4 | CTL07 PASS E17, CTL08 PASS E18 | Transport and provider review leave callback authenticity untested |
| R5 | CTL09 PASS E19 | The drill supplies no measured settlement recovery time |

The simulated A01 correction changes only CTL01 to PASS. No evidence
establishes that all sessions were revoked or other leavers were checked.

### How losses could develop

**Fraud and investigation costs.** A retained privileged account could
change payment permissions. If the first disputed settlement comes after
the retrievable log window, investigators may have to reconcile records
with each processor. Ask for transaction limits, the longest detection
delay and the proportion of changes requiring a second person.

**Disclosure and response costs.** If an anonymous reader can download
evidence, encryption at rest may offer little protection during retrieval.
Determine what was accessible, for how long and which contracts require
notice. The sample does not demonstrate that anyone accessed the records.

**Interruption.** A processor outage during settlement could leave a queue
of unmatched payments after service restoration. Estimate backlog exposure
from measured peak volume, outage duration and reconciliation capacity.
Obtain these inputs before estimating a business interruption limit.

## 2 · Governance questions and underwriting conditions

The [risk owners](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/risks.csv) are operational contacts. The workbook
does not identify board oversight, escalation cadence or the authority to
accept a material exposure. Ask for the committee charter, a recent decision
record and evidence that management followed up on an overdue finding.

### Questions for the CISO

- Who can override separation controls during an emergency, and who
  verifies that temporary access is removed?
- How do you identify every exposed object and reconcile access events
  during a possible disclosure?
- Which processor failures trigger board notification, and how does a
  drill establish that the backlog can be cleared within tolerance?

### Three recommendations

1. **Identity owner P007.** Reconcile every departure and administrator
   grant to HR and approval records. Require an independent sample of
   revocations and session invalidation before allowing access credit.
2. **Storage owner P003.** Establish the exposure interval, obtain a
   permissions export and an authorized denial test, and document the
   incident assessment before reconsidering disclosure exposure.
3. **Investigation owner P004.** Demonstrate retrieval of the oldest
   required event and lead a timed investigation and settlement exercise
   with the processor. Require a documented executive disposition of gaps.

If any evidence is absent, keep that condition open. Revisit the decision
on material changes to the payment flow or evidence boundary.

## Comparative review

Use the [disclosure rubric](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/underwriting-rubric.md) for a separate
two-issuer assessment. Both issuer columns remain unscored until primary
filings are available. Keep the fictional results out of those columns.

### What I would do differently in production

Have an independent analyst reconcile the reporting window, amendments,
incident updates and financial loss evidence. A second review takes time
but reduces the chance that an obsolete disclosure drives pricing.

### Lessons learned

Reperforming the [trace checks](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_underwriting.py) shows
why a single pass cannot settle a risk. R2 has both a pass and a failure.
Run `python -m unittest discover -s tests -p test_underwriting.py` from the
repository root. Verification covers local traceability only. Real issuer
research, independent scoring and shipping remain outstanding.

# M05 · Enterprise Risk Register

The risk committee needs to decide which exposures should delay customer
onboarding. This GHM register interpretation connects five fictional risk
scenarios to assets, obligations, owners, findings and suggested treatments.

**[Read the synthetic register](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/risks.md)** · [CSV](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/risks.csv) · [People and assets](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/orion.json)

## Rate a scenario

Assume a twelve-month horizon and assess the most credible consequence.
Inherent risk assumes existing safeguards are absent. Current residual risk
credits only assumed existing safeguards, before proposed treatments.
All numbers are illustrative judgments without incident frequency or loss data.

Score | Likelihood | Impact
---|---|---
1 | Exceptional combination of events | Internal correction only
2 | Unlikely but plausible | Limited rework within one team
3 | Credible during the year | Customer delay requiring support
4 | Likely given a known weakness | Material interruption or unauthorized changes
5 | Expected repeatedly without safeguards | Severe disclosure or widespread settlement harm

Multiply likelihood by impact. Prioritize critical (16–25) immediately,
high (10–15) within a week, moderate (5–9) within a month and low (1–4)
at quarterly review. These are proposed triage windows.

## Review the evidence and choose treatment

Use the [baseline findings](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/workbook.md) and [evidence requests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/requests.md)
by control and evidence ID. Check the corresponding [obligation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/catalog.json).
Do not count the separate stale drill or the simulated retest as baseline evidence.

- **R1** receives partial likelihood credit for MFA. The [two access findings](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/access.md)
  keep it critical. Closing A01 alone leaves A02 unresolved.
- **R2** retains its full rating. Public access can expose readable objects
  even when the storage layer encrypts data at rest.
- **R3** receives limited credit for logging. E20 remains missing, so
  retention earns no credit. P004 owns exposure while P002 supplies evidence.
- **R4** assumes transport protection and provider oversight reduce likelihood.
  Neither proves that callbacks are authenticated.
- **R5** assumes restore testing helps recovery. Obtain measured recovery
  times before reducing impact.

Owners should record treatment, target date and proof in a working copy.
Consider avoiding the activity or transferring defined losses when mitigation
is insufficient. P006 retests and recommends revised ratings. Only P001 can
accept residual exposure in this scenario. Record the rationale, compensating
actions, expiry and reopening triggers. Escalate critical exposure before
onboarding. Reopen decisions after incidents, material changes or expiry.
No sample rating constitutes approval.

After [installation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/README.md), run `python scripts/generate_wave.py`.
The generator joins the shared catalog to evaluation results and adds explicit
scenario judgments. [Verification](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/verification.md) checks joins and arithmetic.
Independent risk calibration and formal acceptance remain outstanding.

[Readiness kit](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M02.md) · [PBC workflow](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M04.md) · [Catalog](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/README.md)

[Supplemental property valuation brief and decision exercise](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/valuation.md)

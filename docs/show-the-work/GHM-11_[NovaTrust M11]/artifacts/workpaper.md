# M11 · Can two audits share a control test?

An assurance lead reviewing the [public reference catalog](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/catalog.json)
needs to know which requests deserve a joint review. Generate the
[directional matrix](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/crosswalk.py) from the checkout
with project dependencies installed.

```sh
PYTHONPATH=src python -m novatrust.crosswalk
PYTHONPATH=src python -m unittest discover -s tests -p test_crosswalk.py
```

## Collection decision

Ten local controls point to 40 candidate links across SOC 2, ISO 27001,
NIST SP 800-53 and PCI DSS. Counting each framework and identifier together
gives 36 distinct targets. Nine current sample observations were received.
No reviewed link or verified evidence reuse is recorded. Keep separate
collection plans until the owners establish common evidence boundaries.

| Repeated candidate | Controls | Why separate evidence may be needed |
|---|---|---|
| ISO A.8.15 | CTL05 and CTL10 | Logging configuration cannot prove retention |
| ISO A.8.24 | CTL03 and CTL07 | Stored evidence and payment traffic use different systems |
| SOC 2 CC6.1 | CTL03 and CTL06 | Encryption settings and sign-in records answer different questions |
| SOC 2 CC7.2 | CTL05 and CTL10 | A delivered event says little about historical retrieval |

The last pair also occurs under ISO. Counting both as savings would
double count the same collection proposal. The missing retention sample
stays unknown even when logging passes. Results apply only to the named
local test and sampled subject.

## Follow up on incomplete collections

Of the 36 candidate targets, 32 have current observations for every linked
local control, two have some and two have none. A failed test with current
evidence counts as received. These counts measure collection only.

The collection_gaps list identifies four affected references. They all
point to the same missing E20 sample. Request it once from the retention
owner, then evaluate its suitability for each reference separately. If E15
also becomes stale, six references have no current observations.

## What I would do differently in production

Use [versioned mapping records](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/architecture/control-contracts.md).
Pin each edition, check source rights, confirm applicability and document
direction and limits. Compare owner, population, period, evidence age,
sampling procedure and permitted audience before sharing an artifact.
Have each assessment owner approve its use and record separate conclusions.
Only then measure avoided collections against a dated request baseline.

## Lessons learned

The [tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_crosswalk.py) show that removing a sample
and aging another leaves all 40 links intact while current observations
fall to seven. Link counts cannot establish assurance coverage.

Delivery and verification are partial. Forty distinct reviewed controls
remain outstanding. The exercise establishes neither ISO edition alignment
nor NIST Moderate baseline membership. Independent framework review,
source clearance and shipping remain open.

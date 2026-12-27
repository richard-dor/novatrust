# Fictional assurance exercises · extended development

Run from the checkout root after installing the project. Both examples
stay outside the wheel. No live service or credentials are needed.

```sh
python -m development.assurance.ssp > plan.json 2> plan.txt
python -m development.assurance.register > register.json
python -m unittest discover -s tests -p test_assurance_extensions.py
```

## M22 · Inspect the historical plan

The payment service includes staff access, managed terminals and logging.
The first ten design targets use the shared catalog and baseline Orion
evidence slots. The five supplemental targets reuse the statement and
resource identifiers from the [enclave exercise](https://github.com/richard-dor/novatrust/blob/faed6658f95839c4495d09c7ed121de2fc6df20d/development/enclave/reconcile.py).
Resource identifiers describe evidence to inspect. No operating effectiveness
is inferred. Reviewers should compare the actual settings separately.

The [archived FedRAMP Rev 4 Moderate profile](https://github.com/18farchive/fedramp-automation/blob/932d00381ecb07f2098e6d1978abc21b3000cbe6/dist/content/rev4/baselines/json/FedRAMP_rev4_MODERATE-baseline_profile.json)
is edition fedramp1.1.0-oscal1.0.0, SHA-256
`957b18f74fb7222bd55b7b926c3755ca4d8ab1c51935e12f4b39514afaf4807b`.
The [CC0 dedication](https://github.com/18farchive/fedramp-automation/blob/932d00381ecb07f2098e6d1978abc21b3000cbe6/LICENSE.md)
covers the source. To reproduce moderate.txt, write each entry of
profile.imports[0].include-controls[0].with-ids in source order with a
trailing LF. Only 15 controls are illustrated. This historical selection
cannot demonstrate current baseline coverage or authorization.

The offline [NIST OSCAL 1.1.3 SSP schema](https://github.com/usnistgov/OSCAL/releases/download/v1.1.3/oscal_ssp_schema.json)
comes from the National Institute of Standards and Technology (NIST).
On 24 December 2026 the project removed trailing whitespace from the schema.
See the [full upstream notice](NIST-NOTICE.txt). Original SHA-256
`da5f452b9e7bdf85246b79ed32475cd419321eb600e6928439ae67aef5a63e53`. See [NIST terms](https://github.com/usnistgov/OSCAL/blob/v1.1.3/LICENSE.md).
The validator limits Unicode name categories to ASCII letters and digits
in memory because Python regular expressions lack Unicode property escapes.
The example checks structure, selected IDs and equality with the bounded
source model. It does not resolve the full imported profile or validate
arbitrary third-party SSPs.

## M23 · Review the clause register

The [fictional instruments](contracts.txt) represent a mixed services
procurement in December 2026 with a specified CMMC level and no waiver.
All four terms are expected at the prime level under these fixed facts.
The parser accepts this narrow grammar only. An omitted award term calls
for review. Each downstream decision uses the order facts independently.

Read the [GSA DFARS source snapshot](https://github.com/GSA/GSA-Acquisition-DFARS/tree/7e609f791af9cc6d8e7d75a7b05c83b1f62c0cb8/dita)
using the section numbers in the output as DITA filenames. Only section
identifiers, edition dates and original analysis appear here.

* 7012(m) covers critical support or covered defense information (CDI).
  Preserve the clause except for party identification. Escalate doubtful
  CDI classification to the contracting officer.
* 7019 is a solicitation provision. It adds no independent subcontract term.
* 7020(g) carries the substance into non-COTS orders. Separately verify
  current assessment status before awarding work subject to 800-171.
* 7021(f) covers non-COTS work processing federal contract information or
  controlled unclassified information, including the fictional CDI here.
  Carry the substance except (e)(1) and check the appropriate status first.

A CUI label alone leaves CDI classification and assessment coverage unresolved.
Critical support remains an independent 7012 trigger. These are review prompts
for the fictional exercise and require human interpretation.

The register is an extract. Its downstream decision is distinct from each
instrument check and pre-award condition. Missing solicitation terms require
review even if the award contains them. A plain month does not identify a
deviation. Only matching explicitly marked 7012 terms in both instruments
select the [2024-O0013 Rev 1](https://www.acq.osd.mil/dpap/policy/policyvault/USA001074-24-DPC.pdf)
exercise variant. Treat unknown waiver, exception or intervening authority
as unresolved. The modeled phase is 2026 only. CMMC status is unverified.
For 7021 carry (f) and omit (e)(1).

### Compare prime scope and downstream facts

For the fictional 2026 procurement without a waiver, change the first line
to use an unspecified CMMC level. The 7021 term now requires review even
where the supplier handles covered information. A COTS-only procurement
excludes all four prescriptions and cannot contain a service order in this
exercise. Use `includes none.` to record an instrument without listed terms.
The register preserves its ID even for omissions. Read the duty as the
rule description. Check expected, present and decision before applying it.
A downstream trigger alone cannot resolve an unexpected or missing term.

### Rev 2 calculation exercise

Run `python -m development.assurance.score`. The example is separate from
the unconfirmed contract variant above. It assumes a documented Cedar
system plan and 110 synthetic observations. Three deductions total nine.
The hand cases use a supplied review of the [DoD methodology v1.2.1,
24 June 2020](https://www.acq.osd.mil/asda/dpc/cp/cyber/docs/safeguarding/NIST-SP-800-171-Assessment-Methodology-Version-1.2.1-6.24.2020.pdf),
scoring section and Annex A. Only five deduction weights are supported.
Unknowns, conflicting observations, unsupported deductions including an
unevidenced 3.12.2 plan, and unresolved temporary deficiencies or enduring
exceptions block a final number. A plan alone earns no points.

Corrective action identifiers follow the M16 key convention using a distinct
Cedar profile. The proposed owner and 30-day window are fictional. No live
work item, assessment submission or CMMC determination is created.

### Separate Class C comparison

Download the [3 December 2026 CR26.v33 rules](https://github.com/FedRAMP/rules/blob/43e916b3ad2c2a82b1bc682df894ec10de25f195/fedramp-consolidated-rules.json)
as raw JSON. Run `python -m development.assurance.comparison rules.json`.
The byte digest is pinned in comparison.py. The rules index is separate
from the historical OSCAL profile. The report retains base IDs, enhancement
IDs, class-specific force and parameter IDs. E01–E10 are reference slots.
E11–E20 are evaluated slots for the same ten controls. The five supplemental
resource references do not have corresponding assessment slots. A match
does not verify parameter values, implementation adequacy or applicability.
Human assessment is pending.

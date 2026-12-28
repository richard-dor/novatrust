# Machine-Readable Control Catalog

**NovaTrust · M10 · Get Hired Month #10** | [Original job posting](https://speedrun-talent-network.com/jobs/compliance-engineer-figma-087fd166)

*Control design · Traceability · Automated validation*

A catalog can contain a reference for every objective and still have no independently reviewed mappings. Orion’s archive example makes that distinction visible before anyone uses a coverage figure in a customer response.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Figma · Compliance Engineer.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to represent control objectives, mappings and test procedures in a form that can be validated automatically.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

The assurance lead needs a traceable route from each archive requirement to a proposed control and a way to test it. A broken reference should be caught before anyone starts collecting evidence.

## 03. Solution overview

I represented five requirements, 25 objectives and their proposed mappings, implementations and manual procedures in a structured catalog. A validator checks the records and generates a separate summary.

## 04. Architecture and design decisions

![5 requirements → 25 proposed mappings → 0 reviewed mappings. A valid structure is the starting point for review.](artifacts/system.svg)

Stable identifiers keep the objective separate from the way it is implemented. The summary counts proposed mappings and reviewed mappings independently so a complete inventory cannot silently become a coverage claim.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Archive control catalog review](artifacts/workpaper.md) | Compare the catalog’s retention requirement with the legal-hold example in the workpaper. |
| [archive-controls.v1.json](artifacts/archive-controls.v1.json) | Inspect the draft requirements, objectives and test procedures |
| [coverage.json](artifacts/coverage.json) | Compare proposed and reviewed mappings |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_archive_controls.py) | Inspect the checks on the reference example |
| [Implementation](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/control_catalog.py) | Follow the decision logic |

## 06. How to explore and reproduce

**In a browser.** Compare the catalog’s retention requirement with the legal-hold example in the workpaper. In the summary, compare the mapping count with reviewed_mappings.

**With Python.** Use Git, Python 3.12 and a POSIX shell. The commands below create a fresh checkout of the [reviewed revision](https://github.com/richard-dor/novatrust/commit/d9033bb3927e010fc9552292056f839f0948bc3c). Installation requires internet access. The review runs locally without cloud credentials.

```sh
git clone https://github.com/richard-dor/novatrust.git
cd novatrust
git checkout --detach d9033bb3927e010fc9552292056f839f0948bc3c
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation --no-deps .
```

Run the reference checks from the repository root. These verify the underlying example. The written recommendations require human review.

~~~sh
python -m novatrust.control_catalog --input src/novatrust/data/archive-controls.v1.json --export-summary
python -m unittest discover -s tests -p 'test_archive_controls.py'
~~~

## 07. Results and business value

The catalog passed structural validation. All 25 mappings still require review. The assurance team can assign validation work without overstating readiness.

## 08. Production considerations

Require an independent reviewer for mapping decisions and retain the exact approved revision. Demonstrate rejection in a controlled change workflow before relying on enforcement. A published coverage site is outside the example.

## 09. Lessons learned

I found that the number most likely to be overlooked was zero. Reporting reviewed mappings next to proposed ones changes how a reader interprets the entire catalog.

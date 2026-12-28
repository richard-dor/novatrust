# Testing IT General Controls

**NovaTrust · M01 · Get Hired Month #01** | [Original job posting](https://speedrun-talent-network.com/jobs/it-compliance-specialist-i-jabil-1920a477)

*Control testing · Sampling · Exception management*

Disabling one former employee’s account changed one test result. It left a privileged grant without approval, a public read path and a gap in audit history. The testing workbook shows why a successful retest can coexist with an open assurance decision.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Jabil · IT Compliance Specialist I.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to test whether IT controls work, document failures and define repeatable pass criteria.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

An assurance lead has to decide what can be reported after a fix. That requires a testable expectation for each control, a reason for selecting the sample and a way to distinguish a failed test from evidence that never arrived.

## 03. Solution overview

I paired ten control procedures with the records needed to repeat each check. The findings log preserves the original exceptions alongside the simulated retest, so the reviewer can identify exactly which conclusion changed.

## 04. Architecture and design decisions

![10 selected tests → Compare E11 twice → 3 unresolved items. One corrected account changes one conclusion.](artifacts/system.svg)

An enabled flag has no meaning without the subject and the expected state. For a former operator, the expected value is false. For audit logging, it is true. Each test makes that distinction explicit before considering the observation.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Control testing workpaper](artifacts/workpaper.md) | Follow CTL01 from the sampling plan to evidence E11 and finding F01. |
| [findings.csv](artifacts/findings.csv) | Trace each exception through the retest |
| [results.json](artifacts/results.json) | Compare recorded outcomes with the workbook |
| [sampling.csv](artifacts/sampling.csv) | Check the selection rationale and population |
| [workbook.csv](artifacts/workbook.csv) | Inspect criteria, evidence and outcomes for all ten checks |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_itgc_workpaper.py) | Inspect the checks on the reference example |

## 06. How to explore and reproduce

**In a browser.** Follow CTL01 from the sampling plan to evidence E11 and finding F01. Compare both result columns, then repeat with CTL10. The latter has no retention observation to test.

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
python -m unittest discover -s tests -p 'test_itgc_workpaper.py'
~~~

## 07. Results and business value

Six passes became seven. Two failures and one unknown remained. The reviewer can narrow follow-up to three unresolved conditions while retaining F01 as a sample retest.

## 08. Production considerations

Obtain the complete control population, justify sample sizes and retain original host outputs. The two requested Linux benchmark tests and their raw host results are outside this example.

## 09. Lessons learned

I could show exactly which account changed. I could not infer how often departures were missed across the company. That distinction belongs alongside the result, where a reviewer might otherwise extrapolate.

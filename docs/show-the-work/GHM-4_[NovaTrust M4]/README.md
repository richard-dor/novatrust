# Audit Evidence Requests and Quality Review

**NovaTrust · M04 · Get Hired Month #04** | [Original job posting](https://jobs.lever.co/hive/9e1ec9b1-a82a-47e9-9574-211efe142642)

*Audit coordination · Evidence integrity · Resubmission*

A departure record was ready for an auditor precisely because it documented a failure clearly. Another record needed replacement before anyone could rely on it. This review separates the quality of the submission from the performance of the control.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Hive · Security Compliance Analyst.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to coordinate audit requests and check that evidence is complete, accurate and ready for an auditor.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

An audit coordinator needs to know which requests are missing, which submissions can be relied on and which control failures need a separate owner. A single completed checkbox cannot answer all three questions.

## 03. Solution overview

I prepared a 40-request snapshot and a detailed review of three submissions. A smaller register preserves the underlying control observations. A replacement exercise shows what happens when the owner supplies a cleaner copy.

## 04. Architecture and design decisions

![40 requests → 4 quality checks → 5 ready to submit. E11 passes evidence review while its control fails.](artifacts/system.svg)

The request tracks collection and review. The control result tracks what happened. Keeping those decisions separate allows a reviewer to accept evidence of a failure without accidentally closing the failure itself.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Audit request quality review](artifacts/workpaper.md) | Find E11, E12 and E15 in the workpaper. |
| [requests.csv](artifacts/requests.csv) | Compare the request population and quality decisions |
| [requests.json](artifacts/requests.json) | Compare the request population and quality decisions |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_requests.py) | Inspect the checks on the reference example |
| [Implementation](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/requests.py) | Follow the decision logic |

## 06. How to explore and reproduce

**In a browser.** Find E11, E12 and E15 in the workpaper. Compare the quality decisions with the control outcomes, then inspect the request identifiers in the 40-row export.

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
python -m novatrust.requests
python -m unittest discover -s tests -p 'test_requests.py'
~~~

## 07. Results and business value

Five requests were ready, three rejected, one pending and 31 missing. The coordinator can direct follow-up to missing items while assurance staff investigate supported failures separately.

## 08. Production considerations

Use authenticated submissions, versioned receipts and independent review. Verify scope and redaction before release. The owner submissions and auditor receipt here are simulated.

## 09. Lessons learned

The most useful example was E11. Rejecting it because access had failed would have discarded the strongest record of the problem.

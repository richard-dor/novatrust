# Evidence Quality and Reviewer Priorities

**NovaTrust · M14 · Get Hired Month #14** | [Original job posting](https://jobs.ashbyhq.com/openai/2893060b-3795-4780-b538-48bb7d52254b)

*Evidence design · Data provenance · Assurance judgment*

A reliable record can show a control failed. A weak record can report success. Orion’s review queue separates evidence quality from the control outcome so reviewers know when to investigate a failure and when to collect better records.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**OpenAI · Technical Product Manager, GRC Systems.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to specify an evidence product and rank records by trustworthiness while preserving the underlying control result.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

An assurance reviewer needs to distinguish a missing record from an incomplete one and decide which records to revisit first. An evidence owner needs a specific reason for each request.

## 03. Solution overview

I built a scoring example for 20 evidence positions. It records the source, observation date, quality gaps and a fingerprint of each record. A synthetic supplement shows how a negative observation differs from missing evidence.

## 04. Architecture and design decisions

![20 evidence positions → 4 quality criteria → Prioritized review. A strong record can document a failed control.](artifacts/system.svg)

Four checks describe evidence quality. None awards a point for a favorable control outcome. A record fingerprint helps detect a change even if the quality score stays the same.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Evidence quality and reviewer decisions](artifacts/workpaper.md) | Compare E11 with E20 in the review queue. |
| [trust.json](artifacts/trust.json) | Compare the scores with the recorded gaps |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_trust.py) | Inspect the checks on the reference example |
| [Implementation](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/trust.py) | Follow the decision logic |

## 06. How to explore and reproduce

**In a browser.** Compare E11 with E20 in the review queue. Then open the baseline test workbook and check whether a retention observation existed before the supplement was introduced.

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
python -m novatrust.trust
python -m unittest discover -s tests -p 'test_trust.py'
~~~

## 07. Results and business value

E11 earns all four quality points even though the departure control failed. The supplemental E20 record earns one point. The distinction directs reviewers toward a control investigation in one case and a better source record in the other.

## 08. Production considerations

Calibrate the weights against independently reviewed examples. Retain source versions and reviewer decisions under controlled access. The prototype has no validated threshold for automated acceptance.

## 09. Lessons learned

My first calculation gave E09 two points. Its date was earlier than the cutoff and the source was indirect and unreviewed. Only the absence of edits earned a point. Writing down each condition made the error visible.

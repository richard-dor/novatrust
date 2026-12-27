# GHM 23 · NovaTrust M23 | Contract flow-down and scoring

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**CX2, Contracts and Compliance Lead**  
[Original job posting](https://speedrun-talent-network.com/jobs/contracts-compliance-lead-cx2-76c5eb7b)  
Get Hired Month · Project 23

## 2. What the job asks for

Identify supplier obligations and show how assessment evidence changes a contractor’s score and corrective work.

## 3. What I built

I traced 12 clause decisions across Cedar, Birch and Maple. A separate synthetic Rev 2 assessment deducted 5, 3 and 1 points from 110 to produce 101.

- [Clause decisions by supplier](artifacts/register.json)
- [Score, deductions and corrective actions](artifacts/score.json)
- [Fictional contract extracts](artifacts/contracts.txt)
- [Clause evaluator](https://github.com/richard-dor/novatrust/blob/10d5bfe45333f8764b205009bc42406ea2694b19/development/assurance/register.py)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/10d5bfe45333f8764b205009bc42406ea2694b19/tests/test_bounded_score.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/10d5bfe45333f8764b205009bc42406ea2694b19/development/assurance/score.py)

**Evidence boundary.** Nine decisions require review. The scoring example assumes a documented system plan and does not establish the contract edition or an official SPRS score.

**How to check it.** The linked revision predates local corrections. To replay the public subset in a fresh Python 3.12 environment at the repository root, use the commands below. Exact reproduction of the local outputs requires the corrected revision and fresh CI.

```sh
git fetch origin refs/pull/32/head
git checkout --detach 10d5bfe45333f8764b205009bc42406ea2694b19
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.assurance.register
python -m development.assurance.score
python -m unittest discover -s tests -p 'test_bounded_score.py'
```

Source before local corrections · [10d5bfe4](https://github.com/richard-dor/novatrust/commit/10d5bfe45333f8764b205009bc42406ea2694b19)

## 4. A picture is worth a thousand words

![Prime instruments · Supplier facts · Clause register · Pre-award review · Flow-down terms](artifacts/system.svg)

## 5. Defensible business value

Contracts staff can separate terms that must flow down from the evidence needed before awarding work.

## 6. Real-world production considerations

Confirm the actual instruments, deviation, data scope and deadlines. Have a qualified reviewer validate deductions and corrective actions.

## 7. Lessons learned

A clause month did not identify its variant. I kept the scoring scenario separate from the award determination.

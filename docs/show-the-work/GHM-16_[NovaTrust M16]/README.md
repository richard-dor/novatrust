# GHM 16 · NovaTrust M16 | Continuous monitoring

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**Coalfire, Senior Site Reliability Engineer, FedRAMP**  
[Original job posting](https://jobs.lever.co/coalfire/e2620778-f8e9-4b22-910e-ae0edfcc8238)  
Get Hired Month · Project 16

## 2. What the job asks for

Reconcile a daily asset inventory and scan against prior findings and close only verified fixes.

## 3. What I built

I compared four asset and rule pairs across two synthetic runs. AWS01 closed its patch finding while AWS02 gained one.

- [Baseline scan](artifacts/baseline.json)
- [Retest scan](artifacts/retest.json)
- [Asset and rule inventory](artifacts/inventory.json)
- [Corrective action register](artifacts/corrective-register.csv)
- [Reassessment and due dates](artifacts/reassessment.review.json)
- [Treatment notes](artifacts/remediation.md)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/aa171ce6b8e278adaaa8e9902ccd5bea4a104fad/tests/test_reassessment.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/aa171ce6b8e278adaaa8e9902ccd5bea4a104fad/development/reassessment/review.py)

**Evidence boundary.** Inventory, snapshots and a corrective register are provided. Live daily collection and a single orchestrated scan command remain open.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git fetch origin refs/pull/18/head
git checkout --detach aa171ce6b8e278adaaa8e9902ccd5bea4a104fad
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.reassessment.review
python -m unittest discover -s tests -p 'test_reassessment.py'
```

Development snapshot · [aa171ce6](https://github.com/richard-dor/novatrust/commit/aa171ce6b8e278adaaa8e9902ccd5bea4a104fad)

## 4. A picture is worth a thousand words

![Asset inventory · Two scan snapshots · Finding reconciliation · New exposure · Verified closure](artifacts/system.svg)

## 5. Defensible business value

The owner sees the new AWS02 exposure even though both runs show 50% passing.

## 6. Real-world production considerations

Bind findings to stable asset and rule IDs. Require comparable profiles and complete coverage before closure.

## 7. Lessons learned

The pass rate stayed flat while the exposed asset changed. I would present openings and closures alongside every percentage.

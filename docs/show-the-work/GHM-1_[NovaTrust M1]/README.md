# GHM 1 · NovaTrust M1 | IT general controls

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Jabil, IT Compliance Specialist I**  
[Original job posting](https://speedrun-talent-network.com/jobs/it-compliance-specialist-i-jabil-1920a477)  
Get Hired Month · Project 1

## 2. What the job asks for

Test whether IT controls work, document failures and define repeatable pass criteria.

## 3. What I built

I paired ten control procedures with targeted samples. The synthetic retest cleared the departed account while the unapproved privilege stayed open.

- [Test procedures and retest](artifacts/workpaper.md)
- [Testing workbook](artifacts/workbook.csv)
- [Sampling plan](artifacts/sampling.csv)
- [Findings and exception log](artifacts/findings.csv)
- [Raw synthetic results](artifacts/results.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_itgc_workpaper.py)

**Evidence boundary.** Two Linux benchmark tests and their raw host results are still missing. The Orion results cover a different environment.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m unittest discover -s tests -p 'test_itgc_workpaper.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Control catalog · Evidence receipts · ITGC tests · Findings log · Retest queue](artifacts/system.svg)

## 5. Defensible business value

An auditor can follow F01 from evidence E11 to a retest without reopening the other nine decisions.

## 6. Real-world production considerations

Reconcile the complete population first. Record host versions and sampling rationale, then have a second tester repeat the exception.

## 7. Lessons learned

One sample gave me a useful test of the rule. It gave me no basis to estimate the failure rate across the company.

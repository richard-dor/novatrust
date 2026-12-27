# GHM 2 · NovaTrust M2 | SOC 2 readiness

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Workstreet, GRC Analyst I, Special Programs**  
[Original job posting](https://ats.rippling.com/workstreet/jobs/daa7b615-ad3b-455f-b50b-fa6d80ab976b)  
Get Hired Month · Project 2

## 2. What the job asks for

Turn a new client kickoff into a defensible first month of SOC 2 preparation.

## 3. What I built

I scoped a fictional scheduling company, assigned work across 30 days and prepared the founder kickoff and policy register.

- [Readiness plan and evidence gaps](artifacts/workpaper.md)
- [Scheduling service policy register](artifacts/policies.md)
- [Kickoff walkthrough](artifacts/kickoff.md)
- [Meeting notes](artifacts/notes.md)
- [30-day tracker](artifacts/tracker.csv)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_readiness.py)

**Evidence boundary.** The kickoff script is available. The five-minute recording and actual policy approvals remain open.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m unittest discover -s tests -p 'test_readiness.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Service boundary · Buyer questions · Readiness review · Policy owners · 30-day plan](artifacts/system.svg)

## 5. Defensible business value

The founder can decide which design gaps to fund before committing to a customer assurance date.

## 6. Real-world production considerations

Validate data flows with engineering, agree on scope with the auditor and preserve evidence over the agreed review period.

## 7. Lessons learned

A day-30 design review cannot answer a buyer asking whether a control operated for months. I would clarify that on the first call.

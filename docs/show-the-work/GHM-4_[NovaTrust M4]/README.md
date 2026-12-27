# GHM 4 · NovaTrust M4 | Auditor evidence requests

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Hive, Security Compliance Analyst**  
[Original job posting](https://jobs.lever.co/hive/9e1ec9b1-a82a-47e9-9574-211efe142642)  
Get Hired Month · Project 4

## 2. What the job asks for

Coordinate audit requests and check that evidence is complete, accurate and ready for an auditor.

## 3. What I built

I assembled a 40-request snapshot and applied quality checks to E11, E12 and E15. E11 was ready to submit even though its control failed.

- [Three QA examples and resubmission](artifacts/workpaper.md)
- [40-request tracker and QA decisions](artifacts/requests.json)
- [Sample register](artifacts/requests.csv)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_requests.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/requests.py)

**Evidence boundary.** The snapshot demonstrates three reviews. Owner submission and auditor receipt are simulated.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m novatrust.requests
python -m unittest discover -s tests -p 'test_requests.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Auditor requests · Owner submissions · Evidence QA · Return for correction · Escalate finding](artifacts/system.svg)

## 5. Defensible business value

The coordinator can separate a request for a better export from a control failure that needs escalation.

## 6. Real-world production considerations

Add restricted storage, receipt dates and reviewer identity. Preserve rejected versions alongside replacements.

## 7. Lessons learned

E15 passed its control but still needed review. One status field would have hidden that distinction.

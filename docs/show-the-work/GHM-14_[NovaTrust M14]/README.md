# GHM 14 · NovaTrust M14 | Evidence quality

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**OpenAI, Technical Product Manager, GRC Systems**  
[Original job posting](https://jobs.ashbyhq.com/openai/2893060b-3795-4780-b538-48bb7d52254b)  
Get Hired Month · Project 14

## 2. What the job asks for

Specify an evidence product and rank records by trustworthiness while preserving the underlying control result.

## 3. What I built

I built a 20-slot ranking prototype. It compares a missing E20 with an observed negative value and records provenance separately from the verdict.

- [Evidence product brief and entity diagram](artifacts/workpaper.md)
- [Ranked evidence and provenance](artifacts/trust.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_trust.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/trust.py)

**Evidence boundary.** The design brief, entity view and prototype are inspectable. Scoring weights still need independent calibration.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m novatrust.trust
python -m unittest discover -s tests -p 'test_trust.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Control · Evidence request · Observation · Provenance score · Control result](artifacts/system.svg)

## 5. Defensible business value

An analyst can prioritize reliable failure evidence for remediation and send missing observations back to collection.

## 6. Real-world production considerations

Authenticate collectors, retain original bytes and compare the ranking with blind reviewer judgments before using it for triage.

## 7. Lessons learned

A trustworthy report of failure can deserve a high score. I kept evidence quality separate from control success.

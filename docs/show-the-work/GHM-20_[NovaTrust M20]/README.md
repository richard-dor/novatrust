# GHM 20 · NovaTrust M20 | Enclave configuration

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**Global Com, CMMC GRC Engineer, Microsoft GCC High**  
[Original job posting · Club Slack access required](https://grc-engineering-club.slack.com/archives/C0981F2R95E/p1795451704718789)  
Get Hired Month · Project 20

## 2. What the job asks for

Compare the security plan with exported settings and identify the evidence behind each discrepancy.

## 3. What I built

I compared eight statements with a fictional tenant export. Five matched, two failed and one was unknown. A3 specifies 15 minutes while the export shows 30.

- [Configuration export](artifacts/export.json)
- [Evidence map and discrepancies](artifacts/enclave.reconcile.json)
- [SSP excerpt and proposed amendment](artifacts/plan.md)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/faed6658f95839c4495d09c7ed121de2fc6df20d/tests/test_enclave.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/faed6658f95839c4495d09c7ed121de2fc6df20d/development/enclave/reconcile.py)

**Evidence boundary.** The proposed plan edit preserves the 15-minute target. Live Microsoft365DSC extraction and assessment-objective validation remain open.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git fetch origin refs/pull/22/head
git checkout --detach faed6658f95839c4495d09c7ed121de2fc6df20d
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.enclave.reconcile
python -m unittest discover -s tests -p 'test_enclave.py'
```

Development snapshot · [faed6658](https://github.com/richard-dor/novatrust/commit/faed6658f95839c4495d09c7ed121de2fc6df20d)

## 4. A picture is worth a thousand words

![SSP statements · Tenant export · Configuration review · Owner correction · SSP clarification](artifacts/system.svg)

## 5. Defensible business value

The endpoint owner gets a specific timer to investigate without silently weakening the written commitment.

## 6. Real-world production considerations

Verify effective policy assignment, exclusions and actual device behavior. Obtain fresh evidence after correction.

## 7. Lessons learned

An unlock requirement looks reassuring even when the timer never locks the device. I had to test the settings together.

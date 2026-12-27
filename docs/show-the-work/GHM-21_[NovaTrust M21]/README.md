# GHM 21 · NovaTrust M21 | Hardening and retest

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**XAI, Security Engineer, GRC Federal Frameworks**  
[Original job posting](https://job-boards.greenhouse.io/xai/jobs/5271634007) · [Related posting · SentiLink](https://speedrun-talent-network.com/jobs/senior-cloud-security-engineer-fedramp-sentilink-99060cec)  
Get Hired Month · Project 21

## 2. What the job asks for

Use comparable scan results to track hardening work, record remaining exposure and demonstrate improvement.

## 3. What I built

I processed two synthetic XCCDF results. Passing checks rose from 1/4 to 2/4, or 25% to 50%. AUDIT closed, IDLE stayed open and ARCHIVE needs review.

- [Baseline scan](artifacts/baseline.xml)
- [Retest scan](artifacts/retest.xml)
- [Asset and rule inventory](artifacts/inventory.json)
- [Corrective action register](artifacts/corrective-register.csv)
- [Reassessment and due dates](artifacts/reassessment.xccdf.json)
- [Treatment notes](artifacts/remediation.md)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/aa171ce6b8e278adaaa8e9902ccd5bea4a104fad/tests/test_xccdf.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/aa171ce6b8e278adaaa8e9902ccd5bea4a104fad/development/reassessment/xccdf.py)

**Evidence boundary.** The before and after reports and corrective register are included. No live STIG hardening or general SCAP conformance is claimed.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git fetch origin refs/pull/18/head
git checkout --detach aa171ce6b8e278adaaa8e9902ccd5bea4a104fad
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.reassessment.xccdf
python -m unittest discover -s tests -p 'test_xccdf.py'
```

Development snapshot · [aa171ce6](https://github.com/richard-dor/novatrust/commit/aa171ce6b8e278adaaa8e9902ccd5bea4a104fad)

## 4. A picture is worth a thousand words

![Baseline XCCDF · Retest XCCDF · Rule comparison · Corrective register · Pass rate](artifacts/system.svg)

## 5. Defensible business value

The reviewer can see the 25 percentage-point improvement and the unresolved check that still needs investigation.

## 6. Real-world production considerations

Pin benchmark editions and asset identifiers. Run authorized scans in an isolated lab and retain the raw reports.

## 7. Lessons learned

ARCHIVE moved from error to unchecked. Neither state is a pass, so I retained it for review.

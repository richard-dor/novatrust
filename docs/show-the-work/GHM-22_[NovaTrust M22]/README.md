# GHM 22 · NovaTrust M22 | Machine-readable system security plan

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**Zscaler, Security Compliance Specialist**  
[Original job posting](https://job-boards.greenhouse.io/zscaler/jobs/5239707007)  
Get Hired Month · Project 22

## 2. What the job asks for

Produce a reproducible OSCAL security plan that an assessor can validate and read.

## 3. What I built

I generated a fictional 15-control SSP and its text view. A separate Class C comparison identified 47 enhancement entries and nine parameter references.

- [Machine-readable OSCAL plan](artifacts/ssp.json)
- [Rendered plan](artifacts/ssp.txt)
- [Separate Class C comparison](artifacts/comparison.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/10d5bfe45333f8764b205009bc42406ea2694b19/tests/test_assurance_extensions.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/10d5bfe45333f8764b205009bc42406ea2694b19/development/assurance/ssp.py)

**Evidence boundary.** Local validation covers a historical Rev 4 subset with constrained name validation. Current-profile approval and CI for the corrected revision are pending.

**How to check it.** The linked revision predates local corrections. To replay the public subset in a fresh Python 3.12 environment at the repository root, use the commands below. Exact reproduction of the local outputs requires the corrected revision and fresh CI.

```sh
git fetch origin refs/pull/32/head
git checkout --detach 10d5bfe45333f8764b205009bc42406ea2694b19
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.assurance.ssp
python -m unittest discover -s tests -p 'test_assurance_extensions.py'
```

Source before local corrections · [10d5bfe4](https://github.com/richard-dor/novatrust/commit/10d5bfe45333f8764b205009bc42406ea2694b19)

## 4. A picture is worth a thousand words

![System inventory · Historical profile · OSCAL SSP · Schema validation · Assessor view](artifacts/system.svg)

## 5. Defensible business value

Reviewers can compare the exact statement and evidence references across machine and human views.

## 6. Real-world production considerations

Pin the authoritative profile and schema, resolve parameter values and test component references against the system inventory.

## 7. Lessons learned

A matching control ID is only the start. It told me nothing about whether the implementation met the current parameter values.

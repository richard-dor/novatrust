# GHM 24 · NovaTrust M24 | AI management assurance

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**XAI, Security Engineer, GRC Frameworks and AI Governance**  
[Original job posting](https://job-boards.greenhouse.io/xai/jobs/5007261007) · [Related posting · Applied Intuition](https://speedrun-talent-network.com/jobs/grc-engineer-applied-intuition-3967fe6b)  
Get Hired Month · Project 24

## 2. What the job asks for

Trace AI risks, control design and evidence obligations for one support workflow across management and regulatory frameworks.

## 3. What I built

I linked the SYS008 staff drafting use case to five control proposals, impact assessments, evidence requests and directional mappings.

- [Inventory, impact review, gaps and crosswalk](artifacts/workpaper.md)
- [Proposed controls and test procedures](artifacts/catalog.json)
- [Five open evidence requests](artifacts/queue.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/0694bc5d241404196c15ab7c7239a16cbbf3d467/tests/test_support_assurance.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/0694bc5d241404196c15ab7c7239a16cbbf3d467/development/support/workpaper.py)

**Evidence boundary.** All five requests remain UNKNOWN. No mapping has been approved. Legal applicability, licensed ISO review and supplier evidence remain open.

**How to check it.** The linked revision predates local corrections. To replay the public subset in a fresh Python 3.12 environment at the repository root, use the commands below. Exact reproduction of the local outputs requires the corrected revision and fresh CI.

```sh
git fetch origin refs/pull/33/head
git checkout --detach 0694bc5d241404196c15ab7c7239a16cbbf3d467
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.support.catalog
python -m development.support.workpaper
python -m unittest discover -s tests -p 'test_support_assurance.py'
```

Source before local corrections · [0694bc5d](https://github.com/richard-dor/novatrust/commit/0694bc5d241404196c15ab7c7239a16cbbf3d467)

## 4. A picture is worth a thousand words

![Support inventory · Impact scenarios · AI control design · Evidence queue · Framework review](artifacts/system.svg)

## 5. Defensible business value

The support lead can see which claims depend on supplier facts and which require internal testing before launch.

## 6. Real-world production considerations

Confirm model version, processing region, retention, deployment date and roles. Test case isolation and escalation across languages.

## 7. Lessons learned

A named sender establishes accountability. It does not prove that the sender will catch an invented refund commitment.

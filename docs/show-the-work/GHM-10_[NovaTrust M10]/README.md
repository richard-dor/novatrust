# GHM 10 · NovaTrust M10 | Machine-readable controls

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Figma, Compliance Engineer**  
[Original job posting](https://speedrun-talent-network.com/jobs/compliance-engineer-figma-087fd166)  
Get Hired Month · Project 10

## 2. What the job asks for

Represent control objectives, mappings and test procedures in a form that can be validated automatically.

## 3. What I built

I linked 25 objectives to 25 candidate mappings and 25 manual procedures, then validated their references and lifecycle fields.

- [Control lifecycle and coverage guide](artifacts/workpaper.md)
- [Validated inventory totals](artifacts/coverage.json)
- [Control definitions](artifacts/archive-controls.v1.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_archive_controls.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/control_catalog.py)

**Evidence boundary.** Local rejection tests exist. A deliberately failing pull request and generated framework coverage site remain open.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m novatrust.control_catalog --input src/novatrust/data/archive-controls.v1.json --export-summary
python -m unittest discover -s tests -p 'test_archive_controls.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Control definitions · Mapping records · Schema validation · Rejected records · Coverage summary](artifacts/system.svg)

## 5. Defensible business value

A reviewer can follow an objective to the implementation and procedure that would need updating after a change.

## 6. Real-world production considerations

Enforce schema checks in CI, version records independently and publish reviewed coverage separately from draft coverage.

## 7. Lessons learned

A valid reference tells me the target exists. It cannot tell me whether a control satisfies the requirement.

# GHM 11 · NovaTrust M11 | Common control framework

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Plaid, Security Compliance Lead**  
[Original job posting](https://speedrun-talent-network.com/jobs/security-compliance-lead-plaid-4a4fd836) · [Related posting · Anthropic](https://job-boards.greenhouse.io/anthropic/jobs/5436826008)  
Get Hired Month · Project 11

## 2. What the job asks for

Identify where a control test could serve several frameworks without overstating coverage.

## 3. What I built

I traced ten controls through 40 candidate links to 36 distinct targets. Nine current observations cover all linked inputs for 32 targets.

- [Coverage summary and reuse limits](artifacts/workpaper.md)
- [Directional evidence matrix](artifacts/crosswalk.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_crosswalk.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/crosswalk.py)

**Evidence boundary.** The requested 40 distinct reviewed controls are not delivered. Verified reuse remains zero.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m novatrust.crosswalk
python -m unittest discover -s tests -p 'test_crosswalk.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Control catalog · Evidence slots · Crosswalk · Shared requests · Coverage gaps](artifacts/system.svg)

## 5. Defensible business value

A single request for E20 can address four collection gaps while each framework retains its own assessment.

## 6. Real-world production considerations

Compare periods, system boundaries, population and test procedures before approving shared evidence.

## 7. Lessons learned

I counted the links first. Counting unique targets showed why a dense matrix can still leave gaps.

# GHM 13 · NovaTrust M13 | Compliance data integration

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Anthropic, Staff+ Software Engineer, GRC Platform**  
[Original job posting](https://job-boards.greenhouse.io/anthropic/jobs/5250091008)  
Get Hired Month · Project 13

## 2. What the job asks for

Join HR, cloud, identity and source-control records to find incompatible access across systems.

## 3. What I built

I joined six grants across four assets into 24 results. Five failed and three were unknown. Two directory identities linked to P005.

- [Source model and exception analysis](artifacts/workpaper.md)
- [Joined results and source digests](artifacts/joins.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_joins.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/joins.py)

**Evidence boundary.** The report and data model are available. A live pipeline and one-command interactive dashboard remain open.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m novatrust.joins
python -m unittest discover -s tests -p 'test_joins.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![HR and identity · Cloud and Git grants · Person join · Conflicting access · Unresolved identities](artifacts/system.svg)

## 5. Defensible business value

The reviewer can investigate one person’s combined authority instead of processing unrelated account alerts.

## 6. Real-world production considerations

Version source exports, reconcile row counts and route ambiguous person matches for review before assigning ownership.

## 7. Lessons learned

Grouping by directory login split one person into two. The shared person ID exposed access across both sides of deployment.

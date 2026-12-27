# GHM 15 · NovaTrust M15 | Audit request consolidation

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**Anthropic, Audit, Security GRC**  
[Original job posting](https://job-boards.greenhouse.io/anthropic/jobs/5457137008)  
Get Hired Month · Project 15

## 2. What the job asks for

Combine overlapping audit requests while preserving scope, ownership and a route back to each auditor.

## 3. What I built

I reduced nine synthetic requests to seven proposed owner asks with simulated review. Without review all nine stay separate.

- [Owner asks, origins and review history](artifacts/consolidation.worklist.json)
- [Source requests](artifacts/requests.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/07d8f128cb920a8088b39c4c395135ccee016d18/tests/test_consolidation.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/07d8f128cb920a8088b39c4c395135ccee016d18/development/consolidation/worklist.py)

**Evidence boundary.** No human corrections were recorded. The review trail shows simulated grouping and split decisions only.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git fetch origin refs/pull/23/head
git checkout --detach 07d8f128cb920a8088b39c4c395135ccee016d18
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.consolidation.worklist
python -m unittest discover -s tests -p 'test_consolidation.py'
```

Development snapshot · [07d8f128](https://github.com/richard-dor/novatrust/commit/07d8f128cb920a8088b39c4c395135ccee016d18)

## 4. A picture is worth a thousand words

![Audit requests · Review decisions · Scope comparison · Owner worklist · Audit lineage](artifacts/system.svg)

## 5. Defensible business value

Owners would receive two fewer asks in this sample while coordinators can trace each original request.

## 6. Real-world production considerations

Invalidate approvals when scope, audience or sampling changes. Require human review before sharing restricted evidence.

## 7. Lessons learned

I3 and S3 matched on collection fields. That alone did not grant permission to share their evidence.

# GHM 19 · NovaTrust M19 | SOX change monitoring

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**Anthropic, Security Risk and Compliance, SOX IT**  
[Original job posting](https://job-boards.greenhouse.io/anthropic/jobs/5477464008)  
Get Hired Month · Project 19

## 2. What the job asks for

Test whether every change reaching the main branch has timely authorization from an eligible reviewer.

## 3. What I built

I reconstructed seven fictional updates. Two passed, four failed and one lacked evidence. The audit includes a direct push and an alias-based self-review.

- [Change population](artifacts/population.json)
- [Review decisions](artifacts/evidence.json)
- [All test results](artifacts/changes.audit.json)
- [Failures and unresolved evidence](artifacts/exceptions.json)
- [Auditor narrative](artifacts/narrative.md)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b290cfee8722519d9bc56342f80ca59e0f1dc178/tests/test_change_audit.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/b290cfee8722519d9bc56342f80ca59e0f1dc178/development/changes/audit.py)

**Evidence boundary.** The population, results, exception extract and narrative are synthetic. Live completeness and independent validation remain open.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git fetch origin refs/pull/21/head
git checkout --detach b290cfee8722519d9bc56342f80ca59e0f1dc178
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.changes.audit
python -m unittest discover -s tests -p 'test_change_audit.py'
```

Development snapshot · [b290cfee](https://github.com/richard-dor/novatrust/commit/b290cfee8722519d9bc56342f80ca59e0f1dc178)

## 4. A picture is worth a thousand words

![Branch history · Review identities · Change audit · Exceptions · Evidence gaps](artifacts/system.svg)

## 5. Defensible business value

An auditor can trace a deployment back to the precise revision and see why an apparent approval failed.

## 6. Real-world production considerations

Collect protected branch events independently, reconcile base and tip, and resolve accounts to people before testing segregation.

## 7. Lessons learned

A pull-request-only population missed V3 altogether. I started with branch transitions so a direct push could not disappear.

# M19 · Was every main update independently reviewed?

A change manager needs to identify updates that bypass review, including
those missing from a pull-request list. This is a development-only IT
general control exercise with fictional GitHub events. It provides no
SOX opinion or evidence about any actual repository.

## Reproduce the review

From the checkout root with project dependencies installed, run

```sh
PYTHONPATH=src python -m development.changes.audit
PYTHONPATH=src python -m unittest discover -s tests -p test_change_audit.py
```

The [population](https://github.com/richard-dor/novatrust/blob/b290cfee8722519d9bc56342f80ca59e0f1dc178/development/changes/population.json) identifies seven ordered transitions
on fictional/orders main on December 1, 2026 UTC. Include the start and
exclude the end. V labels denote synthetic main revisions and H labels
denote pull heads. These identifiers have no relationship to NovaTrust
pull requests. The [evidence](https://github.com/richard-dor/novatrust/blob/b290cfee8722519d9bc56342f80ca59e0f1dc178/development/changes/evidence.json) holds one effective decision
per review stage. The [audit](https://github.com/richard-dor/novatrust/blob/b290cfee8722519d9bc56342f80ca59e0f1dc178/development/changes/audit.py) checks the declared count, base,
tip, chronology, chain continuity and unique pull bindings before scoring.

## Control narrative

For every update, the change manager reconciles the merged revision to the
pull record. A normal change needs an eligible reviewer before integration.
Resolve identities to people, exclude the author and integrating actor,
and require an affirmative decision on the exact head. Emergency changes
need separate advance authorization and a review after integration within
24 hours, inclusive. The authorizer cannot perform that review, even
through another login. This illustrative policy accepts UTC timestamps
with a trailing Z and up to six fractional digits. Reject higher precision
because truncation can move late decisions onto the deadline.

Investigate direct pushes immediately. Return stale reviews for a fresh
decision. Reconcile missing evidence before relying on the population.
Retain original records and track corrective decisions separately. No
automated result grants permission to integrate.

| Revision | Expected result | Reason |
|---|---|---|
| V1 | PASS | Independent prior review |
| V2 | FAIL | ALT and DEV resolve to the same person |
| V3 | FAIL | Direct push |
| V4 | FAIL | Approval covers an older head |
| V5 | PASS | Authorized and reviewed exactly at the deadline |
| V6 | FAIL | Retrospective review one minute late |
| V7 | UNKNOWN | Pull evidence absent |

## What I would do differently in production

Obtain a separately authenticated reference log and compare it with all
paginated merge, review and dismissal events. Resolve historical group
eligibility and bot operators at decision time. This costs additional
collection work but detects omissions and stale permissions that a
self-consistent fixture cannot reveal.

## Lessons learned

A pull-only population omits V3. Checking login names alone misses V2.
The [tests](https://github.com/richard-dor/novatrust/blob/b290cfee8722519d9bc56342f80ca59e0f1dc178/tests/test_change_audit.py) keep expected outcomes
separate from the evaluator. They were authored alongside the exercise.
Delivery and verification remain partial pending live completeness
evidence and independent validation. Shipping is blocked.

# M12 · Review a proposed storage change

An infrastructure reviewer needs to distinguish a permitted change from a
temporary exception and a denial. From the checkout with dependencies installed,
run the offline [plan exercise](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/plan.py).

```sh
PYTHONPATH=src python -m novatrust.plan
PYTHONPATH=src python -m unittest discover -s tests -p test_plan.py
```

The input is one [normalized fictional proposal](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/storage-plan.json)
for the archive bucket on SYS004. It declares effective private access,
encryption and logging. These are synthetic assertions, with no Terraform
parser or live provider check. See the [catalog](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/catalog.json)
for candidate framework references.

| Field | Control | Required condition |
|---|---|---|
| private | CTL04 | No anonymous access |
| encrypted | CTL03 | Encryption enabled |
| logging | CTL05 | Cloud audit logging enabled |

The [reference policy](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/core.py) evaluates each field.
Any block dominates. Unknown values block even with matching approval.
Malformed records stop validation. The CLI prints all three examples and
exits successfully on a valid demonstration even when a decision is BLOCK.
It cannot enforce a deployment gate.

## Read the three decisions

1. On December 15, 2026, the public access proposal blocks.
2. A [fictional decision](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/storage-decision.json)
   from active asset owner P003 allows an exception for CTL04 on that
   exact proposal. No waiver is available for encryption or logging.
3. The exception expires at the start of December 16. The same proposal
   blocks again. No observation or real approval changes.

The exercise treats the issue date as inclusive and expiry as exclusive.
The decision starts on December 15. An earlier assessment still blocks.
Reject decisions with no issue date or an empty or reversed interval.
The caller supplies the assessment date and is responsible for its accuracy.

## What I would do differently in production

The caller currently supplies the trusted date and decision. A digest
binds content but cannot authenticate a signer. An independent approval
service should verify identity and bind the exact provider plan, account,
policy revision and effective interval. Recheck immediately before apply
and fail closed on any unsupported resource or validation error. This
adds a dependency but prevents a contributor from approving their own
change by editing the fixture.

## Lessons learned

Changing logging invalidates the old private-access waiver. Even a new
matching waiver leaves the logging failure open. The [tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_plan.py)
exercise both cases, expiry, unknown values and inline approval rejection.
Delivery and verification are partial. Real plan ingestion, enforced CI
decisions and independently approved exceptions remain outstanding.
Shipping is blocked.

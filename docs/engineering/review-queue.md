# Review queue · Reference exercise

An assurance lead needs to see open failures and missing evidence after
a retest. The [queue](../../src/novatrust/review.py) keeps the original
result separate from a fictional, time-limited decision. This is a local
exercise for the human governance gate. It grants no operational authority.

From the checkout root with dependencies installed, run

```sh
PYTHONPATH=src python -m novatrust.review
PYTHONPATH=src python -m unittest discover -s tests -p test_review.py
```

| Stage | CTL01 departure | CTL02 approval | CTL04 storage | CTL10 retention |
|---|---|---|---|---|
| Original assessment | Open | Open | Open | Needs evidence |
| Simulated retest | Pass, off queue | Temporary exception | Open | Needs evidence |
| December 16 review | Pass, off queue | Reopened | Open | Needs evidence |

The [decision fixture](../../src/novatrust/data/review-exercise.json)
identifies P001 as the fictional risk authority and P007 as the owner.
It applies only to the CTL02 failure. Its digest binds the control,
evaluated result, observation, relevant system, applicable account and
person records, and the designated authority ID and full authority record.
Even a rename or contact change requires fresh review. P001 must still be
active and hold the risk authority role. Historical digests without these
bindings cannot authorize a current exception.
Changing E11 leaves the E12 decision intact. Changing E12 invalidates it.
The inclusive start and exclusive expiry use calendar dates.

The original assessment is fixed at December 15, 2026. The next day's
review advances the decision clock only. It supplies no fresh observation.
CTL02 continues to fail, storage stays blocked and no missing evidence can
be waived. A temporary exception has no effect on the preventive decision.

## Trust boundary

The exercise trusts the scenario, decision fixture and review clock.
Anyone editing both scenario and fixture can recompute a digest. A real
workflow needs independent authentication, immutable history, explicit
delegation, revocation and reviewer separation. The local example provides
no signed decision, independent acceptance or live remediation.

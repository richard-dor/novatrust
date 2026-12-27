# M10 · Archive control inventory

An assurance lead can inspect the proposed controls before assigning
collection work. The [draft catalog](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/data/archive-controls.v1.json)
uses the existing [B1 contracts](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/architecture/control-contracts.md).
It leaves the ten reference checks and original B1 example unchanged.

## Reproduce the inventory

From a checkout with project dependencies installed, run

```sh
PYTHONPATH=src python -m novatrust.control_catalog --input src/novatrust/data/archive-controls.v1.json --export-summary
PYTHONPATH=src python -m unittest discover -s tests -p test_archive_controls.py
```

The summary counts 25 original objectives, 25 candidate links and 25 manual
procedures. There are zero reviewed mappings. Every record is a draft.
No procedure has been performed. The fictional source and its five internal
references provide a design exercise only. No external publisher mapping
or benchmark coverage is claimed.

| Proposed internal requirement | Example objective | Evidence to request |
|---|---|---|
| INTAKE | Prevent duplicate delivery on retry | Delivery attempts and inventory |
| ACCESS | Enforce temporary grant duration | Grant times |
| INTEGRITY | Detect gaps in event sequences | Partition offsets |
| RETENTION | Honor preservation orders | Holds and deletion events |
| RESILIENCE | Measure recovery time | Drill timeline |

Trace OBJ_RETRY@1 to MAP_RETRY@1 and REQ_INTAKE@1. IMP_RETRY@1 binds
that candidate link to SYS004 and the proposed decision APP_INTAKE@1.
PROC_RETRY@1 tells an assessor how to group collection attempts. P006
is the proposed objective owner and P003 owns implementation. The
applicability reviewer field identifies a fictional assignment. Applicability
remains undetermined. Preserve missing evidence as unknown.

## What I would do differently in production

Require source rights clearance and an independent reviewer for each
relationship before activation. An operations owner should calibrate the
proposed timing thresholds against actual commitments. That takes longer
than bulk approval but prevents fictional assumptions becoming obligations.

## Lessons learned

The validator rejects public requirement text in the native text field.
Keep reference identifiers there and write original objectives separately.
Counting links would also obscure that five proposals address each internal
reference. The [tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_archive_controls.py) check distinct
statements, procedure links, missing owners and invalid activation.

Delivery and verification are partial. A published coverage site, deliberate
failing pull request, external mappings and release are outside this exercise.

# NVT-5 | Synthetic evidence and boundaries

The README reproduces the Python 3.12 run. The 30 unittest cases exercise the
installed package, including each outcome for each control, invalid and missing
data, changed labels, cross-references, repeated runs and remediation. Documentation
and framework interpretations require human review. This increment is untagged.

## Contracts and coverage

- M01, M03, M09 and M13 share the explicit check registry in
  [core.py](../../src/novatrust/core.py). [Version 2 contracts](../../src/novatrust/contracts.py)
  validate the synthetic [HR, account and configuration snapshot](../../src/novatrust/data/orion.json)
  and [governance catalog](../../src/novatrust/data/catalog.json). Each control
  checks one sampled subject. The access join resolves account → person → HR status.
  A01 is enabled despite P012 leaving. A02 has privilege without approval.
  Other checks interpret true as meeting the named objective. Boolean attestations
  are synthetic inputs, without source authentication or population completeness.
- M04, M05, M08, M10 and M11 use one control ID per test across four frameworks.
  The Markdown catalog doubles as the evidence request list. Follow CTL03 to
  SYS004, R2 and O2 for customer C001. JSON preserves all five risks and three
  sample negotiating positions. Mappings are candidate discussion points only.
  REV-03 adds ISO 27001:2022 Annex A and NIST SP 800-53 Rev. 5 references
  alongside SOC 2 and PCI DSS. Ten tests serve 40 candidate links. Neither
  mapping accuracy nor Moderate baseline coverage has been independently verified.
  REV-01 restores CTL03 encryption, CTL04 storage privacy and CTL05 audit
  logging after CTL01 departure and CTL02 privilege approval.
  CTL06 adds a second barrier against privilege misuse, CTL07 protects transfers,
  CTL08 addresses processor dependency, CTL09 tests recovery and CTL10 tests
  whether logging history remains available.
- M12 (REV-04) reads `"proposal":{"asset":"SYS004","private":false}`
  separately from E14. A public proposal blocks unless
  an optional top-level `"exception":{"owner":"P003","expires":"2026-12-16"}`
  names the active storage owner and has a future exclusive expiry. A null
  state blocks even with an exception. A missing proposal is invalid.
  An exception leaves the observed CTL04 result unchanged.
  This simulates a decision without enforcing infrastructure changes.
- M14 ranks E01–10 (prior) and E11–20 (current) by quality. A present value
  earns one point each for freshness on the assessment date, review, direct
  collection and zero recorded modifications (REV-02). Attested or unknown
  reliability and unknown or positive modification counts earn no points for
  the respective factor. These are synthetic declarations without a verified
  change log. Results sort by descending score out of four with
  ties in ID order. Missing values score zero. E20 is a missing request, so
  20 ranked slots contain 19 observations. Scores never change control outcomes.
  A missing slot, null or stale current value yields UNKNOWN. Invalid structure,
  future dates, unsupported versions or broken links stop evaluation. The fixed
  2026-12-15 UTC clock makes replay independent of local time.

## M02 | SOC 2 readiness

For customer onboarding, scope the payment application, workforce directory,
hosting and evidence store. Treat SYS005 as a dependent provider pending review
of its responsibilities. P007 should revoke departed access and resolve CTL02
approval. P003 should restrict storage and P002 should provide CTL10 retention
records. P006 should independently retest before responding to C001. The single
snapshot cannot establish operating effectiveness over a period.

## M07 | Provisional payment flow

[Online-store scoping exercise and evidence comparison](../capabilities/M07.md)

Assume the customer browser follows a SYS001 redirect to SYS005, submits card
details there and returns a token to SYS001 on SYS003. Confirm redirects, script
ownership, callbacks, logs and backups before excluding any component. Include
SYS002 administrative access and investigate SYS004 for retained payment data.
CTL06 links CC6.1 and PCI DSS 8.4 for authentication. CTL07 links CC6.7 and
4.2 for transmission protection. Applicability depends on actual data and network
boundaries. No SAQ determination or certification.

## M06 | Underwriting view

Defer favorable terms while R1 and R2 remain open. Privileged access and exposed
evidence could compound loss during an incident. CTL03 encryption and CTL06 MFA
reduce some exposure but cannot establish containment. Require approval records,
a private storage retest and retention proof for R3. The A01 correction closes
only one sampled gap. No SEC analysis, loss estimates or live monitoring.

## M09 | External contract evidence

Inspected the [Prowler 5.5.0 distribution](https://pypi.org/project/prowler/5.5.0/)
(Apache-2.0), wheel SHA-256
`f5a712d15f129c3f49f18c26a1277302ed25d5eb0b7692f90bac5768820968a6`.
Its `prowler/lib/outputs/ocsf/ocsf.py` serializes an array of DetectionFinding
records. The check result comes from status_code. Status describes suppression.
Validated the synthetic record with the distribution's pinned py-ocsf-models
0.3.1 DetectionFinding constructor in isolation. Reproduce in a separate venv
from the checkout root with that model package installed.

```sh
python -c 'import json; from py_ocsf_models.events.findings.detection_finding import DetectionFinding; DetectionFinding(**json.load(open("src/novatrust/data/prowler-synthetic.json"))[0])'
```

The adapter validates only the consumed projection for one unsuppressed synthetic
S3 finding, fixed resource and timestamp. REV-06 retains this narrow scope.
The adapter reports CTL04 independently of E14.
No actual scan, broad export compatibility, full OCSF validation or scheduled monitoring.

## PR #2 regression evidence

Python 3.12.14 passed all 30 tests and `pip check`. The baseline produced
6 PASS, 3 FAIL and 1 UNKNOWN. Remediation yielded 7 PASS, 2 FAIL and 1 UNKNOWN.
The public proposal remained blocked in both runs.

- REV-05 stages both reports together and renames the directory only after
  both writes succeed. Use the path printed on success. There is no latest
  alias. Invalid scenario and scanner reruns publish nothing, and the partial
  write test verifies cleanup. Prior directories remain historical.
- REV-07 validates the asset and asset-qualified source against the registered
  test for every prior and current observation, plus the account where relevant.
  Substituted assets, sources and missing bindings fail validation.
- The v2 inputs intentionally reject v1 fixtures. Regenerate from the bundled
  samples because v1 interchanged CTL03 and CTL04 and lacked required provenance.
  The Prowler input version remains unchanged.

## Review status

Original generic examples only. Installed runtime dependency metadata reports MIT
except typing_extensions (PSF-2.0). No scanner code is bundled. Targeted Git history
and staged checks cover common key patterns only. Main reported unprotected at
inspection. Maintainer review of branding, licensing, branch settings, secret
protection and release authorization remains open. At that milestone M15–M30 were unknown. See the [current roadmap](../roadmap.md).

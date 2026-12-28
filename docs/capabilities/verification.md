# M01–M14 acceptance and verification

On 28 December 2026 the maintainer confirmed all three waves at synthetic MVP depth. NVT-ACC-001 examined [e058dbbc](https://github.com/richard-dor/novatrust/commit/e058dbbc6006ef607ccb7aa5e3d64661294b7501) and the separate OCCF workbook. Acceptance covers the capabilities below. Full assignment completion, scale evaluation, integrated CI verification and release authorization remain separate.

- **M01–M05** · Eight Markdown and CSV samples reproduced exactly. Remediation moved one of ten outcomes from FAIL to PASS. One UNKNOWN remained.
- **M06–M08** · Fictional underwriting, provisional payment scoping and training clauses. These exercises establish no legal or compliance conclusions.
- **M09–M10** · Offline Prowler 5.5.0 fixture validated against py-ocsf-models 0.3.1 with Pydantic 1.10.21. The adapter accepted two valid projections and rejected twelve invalid inputs. No live monitoring. Catalog structure passed. Mappings remain draft.
- **M11** · The public Orion spreadsheet records OCCF decisions. Design acceptance leaves all 425 individual control decisions pending at this checkpoint.
- **M12–M14** · Simulated block, exception and expiry, five offline cross-source checks and a 20-slot ranking with a synthetic supplement. Live enforcement and authenticated provenance remain unverified.

Targeted isolated runs passed 44 Wave 2 tests and 18 Wave 3 tests. These runs used selected files and do not establish a clean installation or release readiness.

## Wave 1 assignment boundaries

[Capability catalog](README.md) · [Original scope decision](../decisions/BIP-BOOT-06-mvp-specification.md) · [Engine contract](../engineering/nvt-5.md)

The five kits use the repository's initial acceptance matrix as their reference.
The alignment statements are original interpretations. The repository does
not establish complete original GHM rubrics for these five capabilities.
[Independent review of PR #3](https://github.com/richard-dor/novatrust/pull/3)
accepted the five integrated kits at synthetic MVP depth. The Orion context
differs from the original 40-person SaaS scenario. Full assignment acceptance
and full-release approval remain outstanding.

## Reproduce the published examples

Use the [Python 3.12 installation commands](../../README.md) at the repository
root. Reinstall the package after any fixture or code change. No credentials
or scanner are required.

```sh
python -m unittest discover -s tests -v
python scripts/generate_wave.py
git diff --exit-code -- docs/capabilities/samples
```

The [generator](../../scripts/generate_wave.py) rewrites eight demonstration
files under [samples](samples/workbook.md). Keep reviewer annotations in a
separate copy. Inputs are the installed v2 [scenario](../../src/novatrust/data/orion.json)
and [catalog](../../src/novatrust/data/catalog.json). Suggested procedures,
treatments and assumed risk ratings live in the generator. Its baseline
uses the fixed 15 December 2026 clock. The retest changes only E11 to false.
The independent stale drill changes only the E13 date to 14 December.
No sample alters the installed inputs.

## Verification record

The existing 30 tests passed before Wave 1. The [eight added checks](../../tests/test_wave.py)
cover byte-for-byte regeneration, CLI agreement for the workbook, account joins
and retest, readiness register consistency, stale input replay, risk arithmetic
and references, catalog IDs and local Markdown navigation. The baseline yields
six PASS, three FAIL and one UNKNOWN. After remediation the counts are seven,
two and one respectively. The isolated stale drill makes CTL03 UNKNOWN.

## Reader walkthrough and outstanding work

Kit | Open without installing | Decision to check | Outside demonstrated depth
---|---|---|---
[M01](M01.md) | [Workbook](samples/workbook.md) | Compare CTL01 before and after | Raw artifact inspection, representative sampling and signed workpapers
[M02](M02.md) | [Readiness and briefing](M02.md) | Trace the onboarding hold to E14 and E20 | Assessor-approved scope, complete criteria inventory and period testing
[M03](M03.md) | [Access report](samples/access.md) | Confirm A02 approval stays open despite MFA | Full identity population, live connectors and real revocation
[M04](M04.md) | [PBC tracker](samples/requests.md) | Separate missing E20 from the stale E13 drill | Live collection, protected storage, notification and signed review
[M05](M05.md) | [Risk register](samples/risks.md) | Trace R2 through CTL04 to E14 | Calibrated estimates, management approval and follow-up tracking

Automated checks validate data relationships. Human review must assess policy
adequacy, criterion interpretation and risk judgment. No release gate or
external acceptance is implied.

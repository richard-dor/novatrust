![NovaTrust — Enterprise assurance, from evidence to retest](docs/assets/visuals/nova.gif)

# NovaTrust

**Can you prove that a departed employee lost access?** Follow the evidence at Orion Dynamics, a fictional payment company. NovaTrust runs ten local control checks and shows exactly what changes when you disable one account.

[Inspect access findings](docs/capabilities/samples/access.md) · [Browse capabilities](docs/capabilities/README.md) · [Open the testing workbook](docs/capabilities/samples/workbook.md) · [Offline explorer](docs/assets/visuals/explorer.html)

**Development preview** · Python 3.12+ · Synthetic data · No live remediation or production deployment

## One fix, one changed result

![A01 retest changes CTL01 only. Six passes become seven, three failures become two, one unknown remains.](docs/assets/visuals/retest.gif)

| Evidence | Baseline | Retest | What changed |
|---|---|---|---|
| E11 · Departed account | FAIL | PASS | A01 was disabled in memory. |
| E12 · Privileged approval | FAIL | FAIL | A02 still lacks approval, even with MFA. |
| E14 · Public evidence access | FAIL | FAIL | Public evidence access still fails its check. |
| E20 · Audit history | UNKNOWN | UNKNOWN | The available evidence cannot establish a pass. |

Open **Offline explorer** above, choose **Download raw file** on GitHub, then open the saved HTML locally. Select a control to trace the evidence request, inspect its test and export a JSON or Markdown record. The explorer replays published samples. Run the CLI below to reproduce the assessment.

## Explore the system

| Start with | What you can inspect |
|---|---|
| [Orion Dynamics](docs/scenario/orion-dynamics.md) | The fictional enterprise and its operating assumptions |
| [Evidence requests](docs/capabilities/samples/requests.md) | What an assessor needs to collect |
| [Risk register](docs/capabilities/samples/risks.md) | How findings inform risk decisions |
| [SOC 2 readiness kit](docs/capabilities/M02.md) | Readiness artifacts and limitations |
| [OCCF register](data/occf/README.md) | 425 synthetic inclusion decisions. These are not 425 executable tests. |

**Planning snapshot · 27 December 2026.** Of 30 targets, 14 are in initial release scope and 12 are extended, including the M26 intake for AI vendor assessment. Four remain reserved. M26 is an intake item. The [snapshot catalog](https://github.com/richard-dor/novatrust/blob/27e639dbd32cf32767c11cb2e848aa4818b0124f/docs/capabilities/README.md) lists it as unknown. Scope does not establish acceptance.

## Run Operation Customer Trust

Use Python 3.12+ from the checkout root. The following commands use a POSIX shell.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m pip check
python -m unittest discover -s tests -v
novatrust
novatrust --remediate --output outputs/after
```

Each command prints a unique `Reports:` directory under its output root. Compare
`results.json` and `results.md` in those two directories. The second run disables A01 in memory. The installed package includes
the fixtures. Reinstall after editing the source tree.

```text
PASS=6 FAIL=3 UNKNOWN=1 CTL01=FAIL storage=BLOCK
PASS=7 FAIL=2 UNKNOWN=1 CTL01=PASS storage=BLOCK
```

A successful run exits 0 even with findings. Invalid inputs exit 2. Use only the directory printed
by the successful invocation. Previous runs and legacy root files are historical.
Supply synthetic v2 scenarios and the supported scanner sample with `--scenario PATH` and `--prowler PATH`.
See [slice evidence and boundaries](docs/engineering/nvt-5.md) for the control
assumptions, framework mappings, scanner contract and remaining release gates.


## Architecture and engineering references

[Target architecture diagram](docs/assets/diagrams/architecture.svg) · Planned relationships, separate from the runnable scenario.

## Validate the S1 enterprise blueprint

After installing with the commands below, run `python -m novatrust.blueprint`
to reconcile the [synthetic S1 configuration](src/novatrust/data/orion-enterprise-blueprint.v1.json).
The [003A interface and architecture](docs/architecture/enterprise-blueprint.md)
describe the approved business model and outstanding assumptions. S1 validation
is separate from the S0 assurance demonstration and creates no estate.

## Validate common control contracts

After installation, run `python -m novatrust.control_catalog --export-summary`
for a synthetic example of one objective with two implementations. See the
[003B1 contracts](docs/architecture/control-contracts.md) for revision checks,
applicability, mapping direction and export restrictions. Validation performs
no assessment and makes no compliance determination.

| Start here | Purpose |
|---|---|
| [Decision index](docs/bootstrap-index.md) | Seven bootstrap decisions and three controlling amendments |
| [Capability roadmap](docs/roadmap.md) | All thirty IDs; known vs unknown, initial depth |
| [System context](docs/architecture/system-context.md) | Actors and systems |
| [Logical architecture](docs/architecture/logical-architecture.md) | Module relationships |
| [Future capability extension map](docs/architecture/future-capability-extension-map.md) | Historical planning map through M25 |
| [Data architecture](docs/architecture/data-architecture.md) | Evidence model and flow |
| [Security boundaries](docs/architecture/security-and-trust-boundaries.md) | Defensive design and tests |
| [Scenario](docs/scenario/orion-dynamics.md) | Synthetic enterprise |
| [Implementation handoff](docs/implementation-handoff.md) | Build sequence |
| [Execution plan](docs/engineering/execution-plan.md) | Delivery work packages |
| [Evaluation and release](docs/engineering/evaluation-and-release.md) | Outcome gates |
| [GHM intake](docs/product/GHM-11-14-intake.md) | Original new capability targets |

## Diagram maintenance

The [animation source](docs/assets/visuals/animate.py) include the animation source and a standalone, editable explorer. The explorer uses a dated sample and runs offline. Its source links open GitHub. See the [maintenance notes](docs/assets/visuals/README.md) before changing sample data.

The SVG files are rendered from adjacent Graphviz `.dot` sources. Edit the source and regenerate both in the same change, e.g. `dot -Tsvg docs/assets/diagrams/architecture.dot -o docs/assets/diagrams/architecture.svg`. Graphviz is documentation tooling only, not a new NovaTrust runtime dependency. No external renderer required to view SVG. See [documentation decision](docs/decisions/BIP-AMD-02-documentation-architecture.md). Review labels and layout in the actual repository renderer.

## Publication

MIT is the accepted default for eligible original materials, subject to rights review and verified copyright holder. This public edition uses generic role/ID labels pending rights review. Working names are not legally cleared. No private collaboration URLs or source email contents are included. See [LICENSE](LICENSE) for eligible original material; third-party rights are not granted.

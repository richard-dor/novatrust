# NovaTrust — An Enterprise Assurance System

**GRC Engineering Commons · Documentation baseline v1.1 · 2026-12-15**

**[Browse the public capability catalog](docs/capabilities/README.md)**

Open a synthetic deliverable without installing Python. Start with the [testing workbook](docs/capabilities/samples/workbook.md), [SOC 2 readiness kit](docs/capabilities/M02.md), [access findings](docs/capabilities/samples/access.md), [evidence requests](docs/capabilities/samples/requests.md) or [risk register](docs/capabilities/samples/risks.md).

> [!NOTE]
> Public engineering baseline. The maintainer created this repository on 2026-12-15. NVT-5 implements a local synthetic slice. No deployment or release. All diagrams describe target architecture or accepted decisions, not implementation evidence.

![NovaTrust target logical architecture](docs/assets/diagrams/architecture.svg)

One modular assurance system, thirty target capabilities, fourteen known and in initial release scope. Operation: Customer Trust uses fictional Orion Dynamics. Plug and play, not prompt and pray.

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

## Inspect the synthetic SCF adapter example

[003B2 architecture](docs/architecture/scf-staging.md) · [Reproduction and restricted local verification](docs/engineering/scf-verification.md)

The example uses original miniature inputs. Real-release verification remains
pending outside the cloud. Native references stay separate from the common
control catalog.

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

| Start here | Purpose |
|---|---|
| [Decision index](docs/bootstrap-index.md) | Seven bootstrap decisions and three controlling amendments |
| [Capability roadmap](docs/roadmap.md) | All thirty IDs; known vs unknown, initial depth |
| [System context](docs/architecture/system-context.md) | Actors and systems |
| [Logical architecture](docs/architecture/logical-architecture.md) | Module relationships |
| [Future capability extension map](docs/architecture/future-capability-extension-map.md) | Candidate zones for M15–M24 and undisclosed M25–M30 |
| [Data architecture](docs/architecture/data-architecture.md) | Evidence model and flow |
| [Security boundaries](docs/architecture/security-and-trust-boundaries.md) | Defensive design and tests |
| [Scenario](docs/scenario/orion-dynamics.md) | Synthetic enterprise |
| [Implementation handoff](docs/implementation-handoff.md) | Build sequence |
| [Execution plan](docs/engineering/execution-plan.md) | Delivery work packages |
| [Evaluation and release](docs/engineering/evaluation-and-release.md) | Outcome gates |
| [GHM intake](docs/product/GHM-11-14-intake.md) | Original new capability targets |

## Diagram maintenance

The SVG files are rendered from adjacent Graphviz `.dot` sources. Edit the source and regenerate both in the same change, e.g. `dot -Tsvg docs/assets/diagrams/architecture.dot -o docs/assets/diagrams/architecture.svg`. Graphviz is documentation tooling only, not a new NovaTrust runtime dependency. No external renderer required to view SVG. See [documentation decision](docs/decisions/BIP-AMD-02-documentation-architecture.md). Review labels and layout in the actual repository renderer.

## Publication

MIT is the accepted default for eligible original materials, subject to rights review and verified copyright holder. This public edition uses generic role/ID labels pending rights review. Working names are not legally cleared. No private collaboration URLs or source email contents are included. See [LICENSE](LICENSE) for eligible original material; third-party rights are not granted.

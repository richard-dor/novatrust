![NovaTrust — Enterprise assurance, from evidence to retest](docs/assets/visuals/nova.gif)

# NovaTrust — An Enterprise Assurance System

NovaTrust is an open-source GRC engineering lab for auditors, security engineers and anyone learning how to test controls. Follow a customer assurance request through [Orion Dynamics](docs/scenario/orion-dynamics.md), a fictional payments company. Inspect the evidence, challenge the findings and see what changes after a fix.

**[14 capabilities](docs/capabilities/README.md) · [425 control decisions](data/occf/README.md) · [30 roadmap targets](docs/roadmap.md) · [MIT](LICENSE)**

## Start here

**[Explore the architecture](docs/assets/diagrams/architecture.svg)** · **[Open the testing workbook](docs/capabilities/samples/workbook.md)** · **[Get OCCF.xlsx](data/occf/OCCF.xlsx)**

You can start in a browser. All examples use synthetic data. No cloud account or credentials are needed.

1. **Explore in your browser.** Open the [interactive explorer](docs/assets/visuals/explorer.html) on GitHub and choose **Download raw file**. Open the saved HTML and select **Retest A01**.
2. **Use the workpapers.** Compare the [access findings](docs/capabilities/samples/access.md) with the [evidence requests](docs/capabilities/samples/requests.md) and [risk register](docs/capabilities/samples/risks.md). The CSV files are in the [samples folder](https://github.com/richard-dor/novatrust/tree/main/docs/capabilities/samples).
3. **Run with Python 3.12+.** Follow the commands below to execute ten checks, disable a departed employee’s account in memory and compare the results.

> **Community Preview** · Use the individual files above today. **Code → Download ZIP** gives you the source tree. The separate Community Preview ZIP with **START-HERE.html** is awaiting release.

## Operation Customer Trust

A customer asks whether former employees can still sign in. The access review finds an active account for a departed employee and another account with unapproved privileges. Disable the first account, then check what you can honestly report back.

![A01 retest changes CTL01 only. Six passes become seven, three failures become two, one unknown remains.](docs/assets/visuals/retest.gif)

| Evidence | Baseline | Retest | What changed |
|---|---|---|---|
| E11 · Departed account | FAIL | PASS | A01 was disabled in memory. |
| E12 · Privileged approval | FAIL | FAIL | A02 still lacks approval, even with MFA. |
| E14 · Public evidence access | FAIL | FAIL | Public evidence access still fails its check. |
| E20 · Audit history | UNKNOWN | UNKNOWN | The available evidence cannot establish a pass. |


**Six passes become seven.** Two failures and one unknown remain. Follow [E11 in the workbook](docs/capabilities/samples/workbook.md) to see why fixing one account leaves the other findings open.

## What you can work with

| Area | Guides and exercises |
|---|---|
| Assurance fundamentals | [M01 ITGC testing](docs/capabilities/M01.md) · [M02 SOC 2 readiness](docs/capabilities/M02.md) · [M03 Access reviews](docs/capabilities/M03.md) · [M04 Evidence requests](docs/capabilities/M04.md) · [M05 Risk register](docs/capabilities/M05.md) |
| Business decisions | [M06 Cyber risk memo](docs/capabilities/M06.md) · [M07 Payment scoping](docs/capabilities/M07.md) · [M08 Contract terms](docs/capabilities/M08.md) |
| Controls and monitoring | [M09 Offline monitoring](docs/capabilities/M09.md) · [M10 Control catalog](docs/capabilities/M10.md) · [M11 Common controls](data/occf/README.md) |
| Engineering | [M12 Policy simulation](docs/capabilities/M12.md) · [M13 Cross-source checks](docs/capabilities/M13.md) · [M14 Evidence quality](docs/capabilities/M14.md) |

**Orion Common Control Framework (OCCF)** is spreadsheet-only. Open the [public workbook](data/occf/OCCF.xlsx) or [CSV](data/occf/occf.csv). Filter by owner or scope, then use the **Basis** tab to investigate why a control was selected. All 425 decisions await individual review.

**[M01–M14 accepted at synthetic MVP depth](docs/capabilities/verification.md).** Acceptance covers the exercises above. It establishes no real-world compliance, live monitoring or production enforcement. Of 30 roadmap targets, 12 more are extended work and four are reserved. Formal release remains on hold.

## Run Operation Customer Trust

Download and extract the source tree from **Code → Download ZIP**, or clone this repository. From the folder containing pyproject.toml, use Python 3.12+. The following commands use a POSIX shell.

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

### Validate the S1 enterprise blueprint

After installing with the commands above, run `python -m novatrust.blueprint`
to reconcile the [synthetic S1 configuration](src/novatrust/data/orion-enterprise-blueprint.v1.json).
The [003A interface and architecture](docs/architecture/enterprise-blueprint.md)
describe the approved business model and outstanding assumptions. S1 validation
is separate from the S0 assurance demonstration and creates no estate.

### Validate common control contracts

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

The [animation source](docs/assets/visuals/animate.py) generates both GIFs. The explorer uses a dated sample and runs offline. Its source links open GitHub. See the [maintenance notes](docs/assets/visuals/README.md) before changing sample data.

The SVG files are rendered from adjacent Graphviz `.dot` sources. Edit the source and regenerate both in the same change, e.g. `dot -Tsvg docs/assets/diagrams/architecture.dot -o docs/assets/diagrams/architecture.svg`. Graphviz is documentation tooling only, not a new NovaTrust runtime dependency. No external renderer required to view SVG. See [documentation decision](docs/decisions/BIP-AMD-02-documentation-architecture.md). Review labels and layout in the actual repository renderer.

## Publication

MIT is the accepted default for eligible original materials, subject to rights review and verified copyright holder. This public edition uses generic role/ID labels pending rights review. Working names are not legally cleared. No private collaboration URLs or source email contents are included. See [LICENSE](LICENSE) for eligible original material; third-party rights are not granted.

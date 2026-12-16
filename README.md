# NovaTrust — An Enterprise Assurance System

**GRC Engineering Commons · Documentation baseline v1.1 · 2026-12-15**

> [!NOTE]
> Public engineering baseline. The maintainer created this repository on 2026-12-15. No capability implementation, cloud deployment or release is implied. All diagrams describe target architecture or accepted decisions, not implementation evidence.

![NovaTrust target logical architecture](docs/assets/diagrams/architecture.svg)

One modular assurance system, thirty target capabilities, fourteen known and in initial release scope. Operation: Customer Trust uses fictional Orion Dynamics. Plug and play, not prompt and pray.

| Start here | Purpose |
|---|---|
| [Decision index](docs/bootstrap-index.md) | Seven bootstrap decisions and two accepted amendments |
| [Capability roadmap](docs/roadmap.md) | All thirty IDs; known vs unknown, initial depth |
| [System context](docs/architecture/system-context.md) | Actors and systems |
| [Logical architecture](docs/architecture/logical-architecture.md) | Module relationships |
| [Future capability extension map](docs/architecture/future-capability-extension-map.md) | Candidate attachment zones for unassigned M15–M30 |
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

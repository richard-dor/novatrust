# NovaTrust visual walkthrough

Open explorer.html locally. The evidence tab replays the public [test workbook](https://github.com/richard-dor/novatrust/blob/36a3379fa92af90968c48296807b1e7558100184/docs/capabilities/samples/workbook.md). The architecture tab follows the [target graph](../diagrams/architecture.dot). Select nodes to trace dependencies. No backend or network connection is needed to interact. Source links open GitHub.

## Maintaining this snapshot

The HTML is self-contained. Edit the rows, items, nodes and edges in its inline script together with the source revision and date. Keep the embedded README excerpt and GIF copies aligned with the landing page. The capability view records M01–M14 synthetic MVP acceptance separately from the 425 OCCF reviews and extended development. Verify all status changes against source records.

For optional regeneration, use Python with Pillow and set INTER_FONT_DIR to a folder containing Inter_400Regular.ttf and Inter_700Bold.ttf. Run `python animate.py` here to render both GIFs. Run `node verify.cjs` here for a simulated DOM smoke test. These are documentation tools only.

Check the two result distributions against the sample, preserve the unchanged findings and unknown result, and inspect both themes and narrow screens before merging. The root README contains the textual equivalent. In the explorer the motion toggle also hides animated README images. For reduced motion the text remains available.

The [customer assurance animation](customer-trust.svg) is an editable SVG. It illustrates the workflow. Only the ten-check replay is a measured result. The colored paths animate in sequence and settle into a static overview for reduced motion.

## Engineering reference

[Target architecture diagram](../../../docs/assets/diagrams/architecture.svg) · Planned relationships, separate from the runnable scenario.

### Validate the enterprise blueprint

After following the [installation guide](../../../README.md), run `python -m novatrust.blueprint`
to reconcile the [synthetic enterprise configuration](../../../src/novatrust/data/orion-enterprise-blueprint.v1.json).
The [003A interface and architecture](../../../docs/architecture/enterprise-blueprint.md)
describe the approved business model and outstanding assumptions. The design-stage model (S1) describes the proposed enterprise. The runnable demonstration (S0) tests a smaller sample. This command only checks configuration.

### Check the structure of control records

Use this check when changing identifiers, revisions or relationships between controls. After installation, run `python -m novatrust.control_catalog --export-summary`
for a synthetic example of one objective with two implementations. See the
[003B1 contracts](../../../docs/architecture/control-contracts.md) for revision checks,
applicability, mapping direction and export restrictions. Validation performs
no assessment and makes no compliance determination.

| Start here | Purpose |
|---|---|
| [Decision index](../../../docs/bootstrap-index.md) | Seven bootstrap decisions and three controlling amendments |
| [Capability roadmap](../../../docs/roadmap.md) | All thirty IDs; known vs unknown, initial depth |
| [System context](../../../docs/architecture/system-context.md) | Actors and systems |
| [Logical architecture](../../../docs/architecture/logical-architecture.md) | Module relationships |
| [Future capability extension map](../../../docs/architecture/future-capability-extension-map.md) | Historical planning map through M25 |
| [Data architecture](../../../docs/architecture/data-architecture.md) | Evidence model and flow |
| [Security boundaries](../../../docs/architecture/security-and-trust-boundaries.md) | Defensive design and tests |
| [Scenario](../../../docs/scenario/orion-dynamics.md) | Synthetic enterprise |
| [Implementation handoff](../../../docs/implementation-handoff.md) | Build sequence |
| [Execution plan](../../../docs/engineering/execution-plan.md) | Delivery work packages |
| [Evaluation and release](../../../docs/engineering/evaluation-and-release.md) | Outcome gates |
| [GHM intake](../../../docs/product/GHM-11-14-intake.md) | Original new capability targets |

## Diagram maintenance

The [animation source](../../../docs/assets/visuals/animate.py) generates both GIFs. The explorer uses a dated sample and runs offline. Its source links open GitHub. Edit customer-trust.svg directly for the connected workflow animation.

The diagrams in docs/assets/diagrams are rendered from adjacent Graphviz `.dot` sources. Edit the source and regenerate both in the same change, e.g. `dot -Tsvg docs/assets/diagrams/architecture.dot -o docs/assets/diagrams/architecture.svg`. Graphviz is documentation tooling only, not a new NovaTrust runtime dependency. No external renderer required to view SVG. See [documentation decision](../../../docs/decisions/BIP-AMD-02-documentation-architecture.md). Review labels and layout in the actual repository renderer.


# Logical architecture

**State:** Target design · v1.1 · not verified software

![Logical architecture](../assets/diagrams/architecture.svg)

Modular monolith, explicit registration and versioned contracts. Governance artifacts supply obligations and scope; the catalog maps controls; normalized synthetic inputs feed deterministic checks; the evidence register retains provenance. Policy decisions are distinct from detective test outcomes; evidence trust does not establish control effectiveness. No database or UI required. [Capability acceptance](../roadmap.md) · [Strategy](../decisions/BIP-BOOT-05-solution-space-discovery.md).

## Module contract (proposed design)

A module documents its ID, purpose, input schema/version, output schema/version, dependencies, error handling and evidence references. Documentation/data modules do not need executable plugin wrappers. Implement only as needed; validate actual contracts in tests.

## Extensibility

See [future capability extension map](future-capability-extension-map.md). M15–M21 are scoped for extended development. M22–M30 remain unassigned. The candidate attachment zones are not implementation contracts.

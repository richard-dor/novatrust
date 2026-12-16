# Data architecture and evidence flow

**State:** Conceptual design proposal · v1.1

[003B1 common control contracts](control-contracts.md) implement the source
through procedure portion for synthetic S1 records. The downstream enterprise
assessment model below remains conceptual. The S0 result format is unchanged.

![Conceptual relationships](../assets/diagrams/entities.svg)

Relationships indicate intended associations, not verified cardinalities or database tables. Define cardinality and JSON schemas during implementation. Stable IDs join obligations, risks, controls, tests, subjects, evidence and results. A result references module, control, subject, source, timestamp and evidence. Hashes help detect alteration relative to a trusted reference but do not establish authenticity or tamper-proofing.

![Evidence flow](../assets/diagrams/data-flow.svg)

M14 trust scoring must document factors, missingness, scale and limitations. Missing or malformed evidence cannot produce PASS. Separate evidence quality from effectiveness, findings and acceptance decisions. No live integrations implied.

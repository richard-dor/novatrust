# System context

**State:** S0 reference context · v1.1

For S1, use the [enterprise blueprint and lane topology](enterprise-blueprint.md).
The five systems below retain their original IDs and custodians in the expanded
sixteen-system registry.

![System context](../assets/diagrams/context.svg)

Orion Dynamics is a fictional payments enterprise. The diagram distinguishes provisional payment-provider and hosting relationships from the accepted system registry. Do not infer actual PCI scope or processing architecture. NovaTrust consumes synthetic data, not production credentials. See [BOOT-02](../decisions/BIP-BOOT-02-fictional-enterprise-identity.md) and [BOOT-04](../decisions/BIP-BOOT-04-synthetic-scenario-registry.md).

| System | Owner | Purpose |
|---|---|---|
| SYS001 | P002 | Payment application |
| SYS002 | P007 | Workforce identity |
| SYS003 | P002 | AWS environment |
| SYS004 | P003 | Evidence storage |
| SYS005 | P002 (technical) | External payment provider relationship |

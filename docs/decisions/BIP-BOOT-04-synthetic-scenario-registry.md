# BIP-BOOT-04 — Synthetic scenario registry

**Revision:** 1.1 · **Status:** Accepted, as amended · **Date:** 2026-12-15 · **Authority:** Maintainer

> [!IMPORTANT]
> Expanded registry, five systems and Operation: Customer Trust accepted. Retain stable IDs and replaceable fixtures; additional reporting lines remain implementation decisions. The previous timebox is superseded. See [BIP-AMD-01](BIP-AMD-01-outcome-based-release.md) and [BIP-AMD-02](BIP-AMD-02-documentation-architecture.md).

![organization diagram](../assets/diagrams/organization.svg)

[Editable diagram source](../assets/diagrams/organization.dot). Target design, not verified implementation.

## Original decision record — historical (public edition)

Display names are replaced with role/ID labels for this public edition pending rights review. Original accepted record is preserved separately; IDs, roles, relationships and scope are unchanged.

<details>
<summary>Expand original record; superseded proposals and time limits are historical only</summary>

**Status:** Accepted  
**Date:** 2026-12-11

## Context

Orion Dynamics is a fictional 250-person financial technology and payment services enterprise. NovaTrust requires a reusable synthetic enterprise context for its progressively disclosed thirty capability requirements. Ten are currently known. The registry is a reference fixture, not a production directory or a separate application.

## Proposal

- Maintain original, replaceable JSON fixtures with stable opaque identifiers and explicit relationships. Keep names and scenario data outside core logic. Use a reserved example domain for all synthetic email addresses.
- Represent only a small sample of the fictional workforce initially; do not generate all 250 employees.
- Seed seven workforce personas: P001 Executive P001 (CEO and risk acceptance authority); P002 Architect P002 (Chief Architect); P003 P003 (AI and automation engineer); P004 Operations Lead P004 (Security Operations Lead); P005 Security Engineer P005 (Security Engineer); P006 Assurance Lead P006 (Assurance Lead, separate from implementation); P007 IT Manager P007 (IT Operations Manager). Add synthetic lifecycle test identities as required.
- External personas: C001 Customer C001, C002 Customer C002, C003 Customer C003 (customers or customer representatives); X001 Researcher X001 (external grey-hat researcher, no standing access); T001 Simulated adversary T001 (simulated nation-state-sponsored adversary), led by Adversary Lead T001. All roles and scenarios are original fictional lab constructs.
- Initial business scope: payment services application, workforce identity service, AWS environment, evidence storage, external payment provider. Model payment flows and PCI scope explicitly; do not assume outsourced processing eliminates PCI obligations.
- Initial fixtures: enterprise.json, people.json, external-parties.json, systems.json, access.json, cloud-config.json. Governance records (obligations, risks, controls) remain separate but reference stable identifiers. Add fields and fixtures only when needed.
- Seed one coherent scenario: customer security commitments, unauthorized or stale privileged access, storage configuration checks and missing audit evidence. Use synthetic inputs only. No live adversary activity or real financial data.
- Separate reference fixture from deliberately broken test cases. Document expected PASS/FAIL/UNKNOWN results and validate references. No secrets, real customer data, franchise imagery, dialogue or storylines. Apply Gate 03 publication review; generic replacements must be possible without code changes.

## Accepted decision and amendments

Accepted 2026-12-11: expanded registry, Operation: Customer Trust, all proposed workforce, external stakeholders, reporting relationships and five systems. Add minimal Finance, Legal, HR and Product Engineering personas; individual names and reporting lines for these additions remain implementation decisions. P002 oversees technology, P003 and P007; P004 oversees P005; P006 reports to P001 separately from implementation. System owners: P002 (payment application, AWS, external provider relationship), P007 (identity), P003 (evidence storage). No other modifications. Customer onboarding, SOC 2 readiness and PCI scoping form the scenario.

## Rationale

A shared scenario supports traceability across all known capabilities without duplicating data or overengineering an identity platform. The fixture can grow as new requirements arrive. The initial implementation remains local-first and timeboxed.

## Acceptance criteria

The MVP can reference people, external parties, systems and access records consistently; synthetic test cases are reproducible; replacing display names does not change evaluation results. No claim of comprehensive enterprise coverage.

## Open items

Actual fixture creation, technical validation and name/IP review remain outstanding. No public repository has been provisioned.

</details>

# GHM requirements intake — 2026-12-15
Paraphrased community requirements, not reproduced course content. Job availability not verified. All four now in scope under BIP-AMD-01; original targets below are not mandatory initial depth.

| ID | Employer / role | Requirement | Original acceptance target |
|---|---|---|---|
| M11 | Plaid, Security Compliance Lead; Anthropic also referenced | Common controls and evidence reuse across SOC 2, ISO 27001:2022 Annex A, NIST 800-53 Moderate and PCI DSS | 40 controls, crosswalk and deduplication summary |
| M12 | xAI, Security Engineer, GRC Fintech and Financial Services | Terraform, CI policy checks mapped to controls, governed exceptions | Blocked PR, approved exception, expired exception causes failure |
| M13 | Anthropic, Staff+ Software Engineer, GRC Platform | Collect GitHub, AWS and identity provider data; normalize people/accounts/assets | Five cross-source checks, one-command dashboard and documented data model |
| M14 | OpenAI, Technical Product Manager, GRC Systems | Evidence product spec, entity model, scoring based on source, freshness and modification history | Spec, ERD, Python prototype ranking 20 sample evidence items |

M14 source received 2026-12-15 09:02 UTC. A trust score is not a control-effectiveness determination. Define scoring, missing-data handling and provenance limitations before implementation. No new runtime or database is approved for v0.1.0.


![Capability extensions](../assets/diagrams/extensions.svg)

See [roadmap](../roadmap.md) for initial depth. Original source messages are not included in the public package.

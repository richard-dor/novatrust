# NovaTrust — Implementation handoff

**Revision:** 1.1 · 2026-12-15 | **Status:** bootstrap decisions accepted; implementation not verified

## Mission and authority

Implement NovaTrust v0.1.0, Operation: Customer Trust, for GRC Engineering Commons. One public modular enterprise assurance system, thirty target capabilities, fourteen known. Use the seven accepted bootstrap records and two amendments in [bootstrap-index.md](bootstrap-index.md) as the specification; accepted amendments override proposals. The [roadmap](roadmap.md) is the initial capability register. MIT for eligible original content. No unrelated private branding or data. Do not provision remote resources or publish until the maintainer authorizes execution and publication.

![Delivery flow](assets/diagrams/release.svg)

## Execution sequence

1. Reconcile actual implementation state, elapsed effort, blockers and next measurable outcome; no fixed ceiling. Confirm personal GitHub owner and namespace availability, rights to publish names/content, and dependency licenses. Inspect the existing local workspace for reusable eligible components; do not overwrite unrelated work. No new GitHub organization. If a blocker prevents a required gate, report it and keep work local pending resolution or amendment.
2. Establish a minimal local Git baseline: README, MIT LICENSE with verified copyright holder/year, CONTRIBUTING.md, SECURITY.md, .gitignore, pyproject.toml, decisions, roadmap. Use Python 3.12+, jsonschema, unittest. Keep all decision records intact except explicit, traceable amendments. No live cloud credentials.
3. Implement the vertical slice with explicit module registration and versioned data contracts. Create the expanded Orion Dynamics fixtures: seven accepted leaders, minimal Finance/Legal/HR/Product Engineering representatives, external parties, five systems, generic interchangeable fixtures and deliberate lifecycle/configuration failures. Stable IDs, reserved .example addresses. Keep names separate from logic. Specify source provenance and synthetic status. Define ten controls (five accepted objectives plus five traceably justified additions), three contractual clauses and five risks with linked IDs. Validate schema and referential integrity.
4. Implement deterministic identity and cloud checks, shared ITGC execution, catalog validation, generated PBC/evidence register, JSON and Markdown reports. Provide SOC 2 scope/readiness, PCI data flow/mapping and underwriting-style synthetic risk memo linked to the same records. Use a single documented command, e.g. `python -m novatrust.cli` (proposed interface; verify actual command). Implement M11 cross-framework mappings, M12 preventive check and exception expiry, M13 normalized joins and M14 evidence trust prototype per current roadmap. No claim of full original assignment completion. M06 excludes SEC filings; M09 excludes two weeks of scheduled live monitoring.
5. Implement Prowler structured output adapter: verify supported version and JSON-OCSF contract against official documentation or actual authorized output, create a clearly synthetic compatible fixture, test normalization and malformed input, and distinguish missing/unsupported/invalid input from PASS. Document evidence provenance and fixture-vs-live limitations. Do not install or run live scanning merely to demonstrate the adapter. Report incomplete compatibility if verification fails.
6. Run schema, cross-reference, module-contract and negative-path tests. Demonstrate PASS/FAIL/UNKNOWN across ten controls, fix at least one deliberate failure and rerun. Record actual commands, output, test counts, limitations and lessons. No claim of tamper-proof evidence or production effectiveness. Configure least-privilege CI, pinned actions/dependencies, safe untrusted PR execution; validate clean-clone reproducibility.
7. Review staged files and history for confidential data, secrets, third-party rights, copied course content, attribution and licensing. If character-name or branding risk is unresolved, withhold affected publication or use generic fixtures subject to maintainer decision. Upon explicit authorization, create public `<verified-personal-owner>/novatrust`, initialize/push baseline, configure lean branch governance per Gate 07, verify CI check names before requiring them, record actual settings and exceptions. Tag v0.0.1 only after bootstrap verification; tag v0.1.0 only when release criteria are met. If incomplete, disclose gaps and use an appropriate pre-release or untagged snapshot rather than misrepresent completion.

## Stop rules

Outcome-based release: required gates must pass or be explicitly amended. No UI, database, dynamic plugins, agents, full OSCAL, production scanning or speculative modules. No new external tool beyond selected adapter. Track effort and blockers; no silent weakening of criteria.

## Required return from implementation

Actual repository path/URL (if authorized), commit/tag, files created, implementation coverage M01–M14, tests and reproducibility evidence, Prowler contract/version evidence, security settings verified versus pending, publication review, time consumed, decisions/deviations, blockers, and next actions. Explicitly distinguish planned, implemented, tested and released. Do not claim remote actions or successful tests without evidence.

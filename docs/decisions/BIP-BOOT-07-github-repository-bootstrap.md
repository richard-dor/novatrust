# BIP-BOOT-07 — GitHub repository bootstrap

**Revision:** 1.1 · **Status:** Accepted, as amended · **Date:** 2026-12-15 · **Authority:** Maintainer

> [!IMPORTANT]
> Existing personal GitHub account, public novatrust repository, lean governance. Maintainer subsequently created the public repository at `richard-dor/novatrust` and authorized repository population on 2026-12-15. No new organization. Settings verification remains outstanding. Original time ceiling superseded. See [BIP-AMD-01](BIP-AMD-01-outcome-based-release.md) and [BIP-AMD-02](BIP-AMD-02-documentation-architecture.md).

![repository diagram](../assets/diagrams/repository.svg)

[Editable diagram source](../assets/diagrams/repository.dot). Target design, not verified implementation.

## Original decision record — historical

<details>
<summary>Expand original record; superseded proposals and time limits are historical only</summary>

**Status:** Accepted (see controlling amendment below)
**Date:** 2026-12-11

## Context
GRC Engineering Commons maintains NovaTrust, an open-source enterprise assurance system. Gates 01–06 establish the identity, synthetic enterprise, publication policy, scenario registry, architecture and MVP. One public repository supports all thirty target capabilities; ten are currently known.

## Proposed decision
- Preferred owner: separate GRC Engineering Commons GitHub organization, slug `grc-engineering-commons` subject to availability and clearance. Alternative: existing personal account, with no unrelated product branding.
- Repository: `novatrust`; public visibility; description: `NovaTrust — An Enterprise Assurance System. Modular, evidence-driven, open-source assurance engineering.`
- Default branch `main`; short-lived feature branches and pull requests; squash merge; delete merged branches; no force pushes or branch deletion. Require CI checks once the workflow has run and its check names are known. No mandatory independent approval while there is only one maintainer; revisit when another reviewer is available.
- MIT license for eligible original materials; README, CONTRIBUTING.md, SECURITY.md, .gitignore, pyproject.toml, docs/decisions/ containing seven accepted sanitized Markdown records; lightweight capability roadmap; instantiate package directories only when used.
- GitHub Actions: least-privilege read-only contents by default, schema validation and unit tests; no privileged execution of untrusted fork code; pin dependencies and third-party actions appropriately; no secrets or cloud credentials required.
- Enable available secret scanning/push protection and dependency alerts; confirm actual settings and plan support. Issues enabled; external pull requests reviewed by maintainer.
- Release v0.1.0 only after implementation and verification; document any unmet criteria. No claim of implementation at bootstrap.

## Provisioning sequence
Verify owner and name availability, review sanitized records and license eligibility, establish namespace if approved, create repository, initialize files, push baseline, configure and verify settings, record actual URL and exceptions. If organization creation is unavailable through the connected interface, maintainer creates it through GitHub UI; do not silently substitute a personal namespace.

## Rationale and consequences
Separate public ownership/branding, one modular codebase, reproducible engineering and minimal governance overhead. Public history is durable; review before pushing. Avoid speculative modules, infrastructure and governance overhead. Existing six-hour total bootstrap and MVP budget remains in force.

## Outstanding
Owner selection, name availability and trademark clearance, organization creation permissions, actual GitHub settings availability, review of all staged records, dependency/license verification and implementation tests. No repository or organization has been provisioned by this decision.

## Accepted amendment — controlling decision
Accepted December 11, 2026: existing personal GitHub account; public `novatrust` repository; lean governance; implementation handoff only; no other modifications. This supersedes the proposed separate organization and related provisioning instructions. Remote provisioning remains unauthorized until separately approved.

</details>

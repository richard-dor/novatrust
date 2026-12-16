# BIP-AMD-02 — Repository-native visual documentation

**Status:** Accepted · **Version:** 1.0 · **Date:** 2026-12-15 · **Authority:** Maintainer

> [!IMPORTANT]
> GitHub owns canonical engineering documentation. Confluence retains operational summaries and links; existing documents remain. Use version-controlled diagram sources and portable rendered assets. Additional amendments: none.

![Documentation authority](../assets/diagrams/authority.svg)

| Information | Authority |
|---|---|
| Code, technical architecture, technical decisions, schemas, contracts, threats, tests, sanitized reproducible evidence | Repository |
| Operating agreements, coordination, publication planning | Confluence |
| Work status, acceptance and release readiness | Jira; link engineering evidence |
| Exploration | ChatGPT; not canonical |
| Decisions | Maintainer |

## Operating controls

- Preserve identifiers, historical decisions and explicit supersession. Technical changes and relevant diagrams travel in the same PR. Do not maintain two authoritative copies.
- Confluence technical summaries reference canonical repository paths and reviewed revisions when repository exists; avoid reproducing every diagram. Existing records retained.
- Render critical diagrams to portable SVG with editable source; use concise accessible captions and textual acceptance criteria. Label target, implemented and verified views distinctly.
- Review public content for rights, confidential details and secrets. Do not publish internal collaboration URLs or private source messages. No remote creation or publication authorized by this decision.

## Trade-offs

Repository portability and reviewability outweigh duplicating visuals in Confluence. Risks: stale summaries, unsupported renderer syntax, inaccessible diagrams, false implementation claims and rights exposure. Mitigate with a single authority, source/render pairing, readable textual equivalents and review gates.

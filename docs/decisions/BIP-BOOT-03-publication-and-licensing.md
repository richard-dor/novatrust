# BIP-BOOT-03 — Publication and licensing

**Revision:** 1.1 · **Status:** Accepted, as amended · **Date:** 2026-12-15 · **Authority:** Maintainer

> [!IMPORTANT]
> MIT applies only to eligible original materials. Review rights, confidentiality and secrets; keep generic replacement fixtures; explicit publication authorization remains required. See [BIP-AMD-01](BIP-AMD-01-outcome-based-release.md) and [BIP-AMD-02](BIP-AMD-02-documentation-architecture.md).

![publication diagram](../assets/diagrams/publication.svg)

[Editable diagram source](../assets/diagrams/publication.dot). Target design, not verified implementation.

## Original decision record — historical

<details>
<summary>Expand original record; superseded proposals and time limits are historical only</summary>

**Status:** Accepted  
**Date:** 2026-12-11

## Context

GRC Engineering Commons intends NovaTrust to be openly reusable, including downstream commercial use. Publication must not expose confidential information or grant rights the maintainers do not possess.

## Accepted decision

- Public by design; publish original source code, tests, sanitized decisions and independently created examples after a lightweight publication review.
- Default license: MIT for original software and associated technical documentation, including IaC, schemas and tests. MIT is the repository-wide default for all eligible original materials.
- Original synthetic datasets may be distributed under MIT to the extent applicable rights are held. No actual personal, financial or customer data.
- Use character-inspired names in public, replaceable synthetic datasets, with original roles and scenarios and acknowledged residual IP risk. Never embed names in core logic. Exclude protected imagery, dialogue, backstories and implied affiliation. Maintain generic substitutes; withhold or replace references if publication review identifies concerns.
- Preserve third-party licenses and notices; do not copy restricted course materials, starter code or standards text without permission. Attribute community inspiration independently of any claim of endorsement.
- Maintain LICENSE, README license scope, and third-party notices when needed. Review contributions for authority to license; use a lightweight contribution policy initially. Community issues and pull requests are welcome, subject to maintainer review.
- Before publication: review staged changes and history for secrets, personal information, confidential material, third-party rights and unsafe operational exposure; use secret scanning where available. Publish limitations and responsible vulnerability reporting instructions. Public visibility does not require exposing sensitive operational configurations.
- No separate private commercial work or brand references in public artifacts.

## Rationale

Permissive licensing supports modification, redistribution and commercial reuse with minimal obligations. Clear rights boundaries and replaceable fixtures protect portability and reduce downstream ambiguity. MIT requires preservation of copyright and permission notices and disclaims warranty; CC BY 4.0 requires attribution, license identification and indication of changes. Neither license grants rights in third-party material that the licensor does not control.

## References

- MIT license: https://opensource.org/license/mit
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- US Copyright Office copyright FAQ: https://www.copyright.gov/help/faq/faq-protect.html

## Open items

Acceptance recorded without additional modifications. The accepted options supersede the alternative publication and licensing proposals. No license has yet been applied to a repository. Name clearance, third-party license inventory and legal review remain outstanding; this proposal is not legal clearance.

</details>

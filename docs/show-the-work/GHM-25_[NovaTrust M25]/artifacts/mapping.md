# SYS008-DRAFT | Rule mapping

These are engineering interpretations for review. The ISO columns identify candidate Annex A controls. The final column uses Article 26 of Regulation (EU) 2024/1689 as a conditional comparison for high-risk deployers. This fictional workflow has no established high-risk classification. No legal applicability, conformity or certification is asserted.

Rule | ISO/IEC 27001:2022 | ISO/IEC 42001:2023 | EU AI Act comparison
---|---|---|---
AG01 | A.5.16 · identify the caller | A.3.2 · assign workflow roles | 26(1) · limiting the use context can support operation within instructions. No specific tenant rule inferred.
AG02 | A.8.3 · restrict information access | A.9.2 · define permitted uses | 26(4) · input scope is relevant where the deployer controls inputs. The excerpt filter does not prove representativeness.
AG03 | A.5.3 · separate duties | A.3.2 · assign reviewer responsibility | 26(2) · independent review supports human oversight. Competence and authority need separate evidence.
AG04 | A.5.15 · deny actions outside policy | A.9.4 · constrain intended use | 26(1) · bound tools to staff drafting. No statutory prohibition on a specific tool is inferred.
AG05 | A.8.15 · log decisions | A.6.2.8 · record AI events | 26(6) · compare log retention obligations. Ephemeral traces do not meet a retention requirement.
AG06 | A.8.16 · review activity | A.6.2.6 · monitor operation | 26(5) · monitoring and escalation need an operational owner. Tests alone do not show incident handling.

Review against licensed [ISO/IEC 27001](https://www.iso.org/standard/27001) and [ISO/IEC 42001](https://www.iso.org/standard/81230.html) texts, applicable amendments and [Article 26](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26). Confirm role, jurisdiction, classification and effective dates separately.

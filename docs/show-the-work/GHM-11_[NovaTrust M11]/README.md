# Orion Common Control Framework

**NovaTrust · M11 · Get Hired Month #11** | [Original job posting](https://speedrun-talent-network.com/jobs/security-compliance-lead-plaid-4a4fd836) · [Related posting · Anthropic](https://job-boards.greenhouse.io/anthropic/jobs/5436826008)

*Control selection · Accountability · Evidence reuse*

Which controls belong in Orion’s assurance program, and why? The Orion Common Control Framework (OCCF) records 425 proposed inclusion decisions across nine operating areas. Every decision still awaits individual review.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Plaid · Security Compliance Lead.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to identify where a control test could serve several frameworks without overstating coverage.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

An assurance team receiving overlapping requests needs to identify the relevant control, its scope and its owner before deciding whether a previous test can be used again. The first decision is whether the control belongs in scope.

## 03. Solution overview

I organized Orion’s selection decisions in a workbook. Its Register connects each identifier to an operating area, a reason for inclusion, a risk area, an owner role and a review status. The Basis sheet explains the rationale behind each selection category.

## 04. Architecture and design decisions

![9 operating areas → 425 decisions → 425 pending reviews. An inclusion decision is not a test result.](artifacts/system.svg)

The workbook separates a decision to include a control from a judgment about its effectiveness. The accompanying CSV is a portable copy of the register. The workbook remains the source of record.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Orion Common Control Framework · Selection review](artifacts/workpaper.md) | Open the workbook and select Register. |
| [OCCF workbook](../../../data/occf/OCCF.xlsx) | Inspect Dashboard, Register and Basis |
| [Public register](../../../data/occf/occf.csv) | Inspect all 425 inclusion decisions |

## 06. How to explore and reproduce

**In the workbook.** Open the workbook and select Register. Find OCCF-0001 and follow RISK-2 to Basis. Compare it with OCCF-0002, then filter the review status. The public extract contains the same seven fields.

## 07. Results and business value

The register distinguishes 100 mandatory, 44 voluntarily adopted and 281 risk-driven decisions. No individual decision has been approved. The register cannot support a claim of verified testing or cross-framework reuse.

## 08. Production considerations

Confirm the obligation, scope and owner for each selected control. Before reusing evidence, compare assessment periods, populations and test criteria. The original project’s multi-framework reuse objective remains open.

## 09. Lessons learned

I found that a selection count was easy to mistake for assurance coverage. Separating the reason for inclusion from review status makes it possible to discuss the size of the program honestly.

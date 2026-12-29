![NovaTrust — Enterprise trust & assurance, engineered as code](docs/assets/visuals/nova.gif)

# NovaTrust — An Enterprise Assurance System

What would governance, risk management and compliance (GRC) look like if we engineered them into the fabric of an enterprise from the ground up?

A company can pass an audit, run a polished trust portal, fill SharePoint with PDF policies and standard operating procedures, and go through the annual rituals of a SOC 2 examination and an ISMS review. It can still struggle to answer three basic questions about its ability to honor its commitments.

When a product or a requirement changes, which commitments are affected? Who owns the risk? What evidence would justify moving forward?

The answers are often scattered across contracts, system records, risk registers and audit files. Each time something changes, teams have to piece the story back together.

NovaTrust is an open-source project that brings those decisions into the design and operation of the business. It applies engineering practices to GRC. Teams define what a control must achieve, turn repeatable checks into code, and keep the evidence and reasoning behind each decision available for the next review.

[Orion Dynamics](docs/scenario/orion-dynamics.md) is the fictional payments company at the heart of NovaTrust. Its products, people, technology, suppliers and customer relationships give the work a common setting. Across that enterprise, the project explores how business leaders set risk priorities, legal teams negotiate commitments, engineers build controls and assurance teams evaluate whether they work.

Created and maintained by [Richard Dor](https://www.linkedin.com/in/richarddor/) · Inspired by the [GRC Engineering Club](https://grcengclub.com/) and its Get Hired Month series.

I am building NovaTrust around a simple idea. Put the Club’s projects inside one company and the work starts to connect. A decision about the scope of a service shapes what an engineer tests, what an auditor can rely on and what the company can promise a customer.

> **Let’s retire checklist-driven compliance.**
>
> Fewer spreadsheets. Fewer screenshots. More APIs, structured data, executable controls and verifiable evidence.
>
> **Show me the JSON file.**  
> *And please, don’t ask me “Who is JSON?”*

**Project status.** The [Community Preview](https://github.com/richard-dor/novatrust/releases/tag/v0.1.0-preview.3) covers 14 capabilities demonstrated with synthetic data. It supports offline testing and review. Live monitoring, production enforcement and certification are outside its scope.

## NovaTrust architecture

The architecture connects three questions that different teams often answer separately. What has the business committed to? How do its systems carry out those commitments? What would give a reviewer confidence in the result?

![NovaTrust architecture showing how business obligations and operating records inform control design, testing, evidence and risk decisions.](docs/assets/visuals/architecture-map.svg)

**Design.** Legal and regulatory requirements, contractual commitments, internal and external issues, and the organization’s risk appetite shape its assurance objectives. A shared control model identifies what each control protects, where it applies, who owns it and what evidence a reviewer needs.

**Implement.** Assurance engineers translate business objectives into durable operating practices, policy rules and repeatable checks. Comparing records across systems can reveal risks that each system, viewed separately, would miss.

**Assure.** Reviewers judge the quality of the evidence separately from the performance of the control. A reliable record of a failure calls for corrective action. A weak record of success calls for better evidence. That distinction guides what teams fix, what they test again and when management should revisit the original decision.

[System design](docs/architecture/logical-architecture.md) · [Data flows](docs/architecture/data-architecture.md) · [Capability roadmap](docs/roadmap.md)

**Available today · M01–M14.** The preview combines working code, decision records and practitioner workpapers. The modules share Orion’s business context. Some connections are made by a reviewer comparing the workpapers. The architecture shows how the pieces fit together, including connections still to be built.

**In development · M15–M27.** M15–M24 define further work in audit, monitoring, customer assurance, change management, security planning, supplier risk and artificial intelligence (AI) governance. [Agent governance](development/agent/demo.py) and [AI vendor assessment](development/vendor/README.md) have local exercises. [M27](docs/roadmap.md#m27-review-design) proposes comparing AI-assisted reviews of 30 System Security Plan statements with independent human judgments.

**Coming later · M28–M30.** Three roadmap slots remain open.

## Start here

**[Explore the architecture](https://novatrust.richarddor.com/#map)** · **[Browse the case studies](#what-you-can-work-with)** · **[Download the offline kit](https://github.com/richard-dor/novatrust/releases/download/v0.1.0-preview.3/NovaTrust-Community-Preview.zip)**

Start in a browser. No installation, cloud account or credentials are required.

1. **See the whole enterprise.** Open the [interactive explorer](https://novatrust.richarddor.com/). Use the architecture map to see how the domains relate, then select a module to inspect its work.
2. **Inspect the engineering.** The [Python package](pyproject.toml) organizes checks by task. JSON Schema defines the expected structure of incoming records. The explorer uses HTML, CSS and JavaScript and works online or offline.
3. **Reproduce the results.** With Python 3.12 or later, follow the [local setup and run instructions](docs/assets/visuals/README.md#run-locally). Compare the results before and after a simulated change against the [testing workbook](docs/capabilities/samples/workbook.md).

> **Work offline.** Download NovaTrust-Community-Preview.zip from the [release assets](https://github.com/richard-dor/novatrust/releases/tag/v0.1.0-preview.3), extract it and open START-HERE.html. GitHub’s Code → Download ZIP provides the source repository.

## What you can work with

Each module opens a case study with the business question, the work performed and links to the supporting evidence. The four domains group the work by the decisions it supports. The final column traces each group to the original Get Hired Month projects.

| Domains | Modules | Get Hired Month Reference |
|---|---|---|
| Assurance fundamentals | [M01 ITGC testing](docs/show-the-work/GHM-1_%5BNovaTrust%20M1%5D/README.md) · [M02 SOC 2 readiness](docs/show-the-work/GHM-2_%5BNovaTrust%20M2%5D/README.md) · [M03 Access reviews](docs/show-the-work/GHM-3_%5BNovaTrust%20M3%5D/README.md) · [M04 Evidence requests](docs/show-the-work/GHM-4_%5BNovaTrust%20M4%5D/README.md) · [M05 Risk register](docs/show-the-work/GHM-5_%5BNovaTrust%20M5%5D/README.md) | #01–05 |
| Business decisions | [M06 Cyber risk memo](docs/show-the-work/GHM-6_%5BNovaTrust%20M6%5D/README.md) · [M07 Payment scoping](docs/show-the-work/GHM-7_%5BNovaTrust%20M7%5D/README.md) · [M08 Contract terms](docs/show-the-work/GHM-8_%5BNovaTrust%20M8%5D/README.md) | #06–08 |
| Controls and monitoring | [M09 Offline monitoring](docs/show-the-work/GHM-9_%5BNovaTrust%20M9%5D/README.md) · [M10 Control catalog](docs/show-the-work/GHM-10_%5BNovaTrust%20M10%5D/README.md) · [M11 Common controls](docs/show-the-work/GHM-11_%5BNovaTrust%20M11%5D/README.md) | #09–11 |
| Engineering | [M12 Policy simulation](docs/show-the-work/GHM-12_%5BNovaTrust%20M12%5D/README.md) · [M13 Cross-source checks](docs/show-the-work/GHM-13_%5BNovaTrust%20M13%5D/README.md) · [M14 Evidence quality](docs/show-the-work/GHM-14_%5BNovaTrust%20M14%5D/README.md) | #12–14 |

## Orion Common Control Framework

**Do once, use many.**

Several security standards, certification programs and customer contracts may require multi-factor authentication (MFA). If Orion creates a separate control for every mention of MFA, teams end up maintaining duplicate descriptions, collecting the same records and testing the same systems repeatedly.

The Orion Common Control Framework (OCCF) brings overlapping requirements together under a common control. Where requirements align, Orion can design, implement, operate and test the control once, then map the results to each obligation. Where a requirement goes further, such as requiring phishing-resistant authentication for administrators, the additional protection gets its own test.

Orion recorded 425 inclusion decisions across nine operating areas. It classified 100 as mandatory, adopted 44 voluntarily and selected 281 in response to risk. All 425 await individual review. Inclusion establishes the proposed scope of a control. Separate testing establishes how well it operates.

[Open the OCCF workbook](data/occf/OCCF.xlsx) · [Browse the register as CSV](data/occf/occf.csv) · [How to read the decisions](data/occf/README.md)

## Go deeper

- **Understand the business.** The [enterprise blueprint](docs/architecture/enterprise-blueprint.md) describes Orion’s people, systems and responsibilities. The [system context](docs/architecture/system-context.md) shows where they interact.
- **Trace the evidence.** Follow [data flows](docs/architecture/data-architecture.md) and examine the [security and trust boundaries](docs/architecture/security-and-trust-boundaries.md) that shape what a reviewer can rely on.
- **Inspect the implementation.** The [engineering guide](docs/assets/visuals/README.md) covers model validation, design decisions and visual maintenance. The [change history](docs/CHANGELOG.md) records how the project has evolved.
- **Challenge and contribute to the work.** [Fork it.](https://github.com/richard-dor/novatrust/fork) Study it. Challenge it. Extend it. Make it your own. Give credit where it's due. And if it helps you land your next role, we'd genuinely love to hear about it. [Contribution guidelines](.github/CONTRIBUTING.md) · [Report a security issue privately](https://github.com/richard-dor/novatrust/security/advisories/new)

## License

NovaTrust is an independent community project. The [MIT license](LICENSE) covers original project material. Third-party materials retain their own terms. Orion Dynamics and its enterprise records are fictional.


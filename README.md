![NovaTrust — Enterprise trust & assurance, engineered as code](docs/assets/visuals/nova.gif)

# NovaTrust — An Enterprise Assurance System

NovaTrust is an open-source enterprise assurance system for governance, risk management, and compliance as code (GRC-as-Code). It translates business obligations into controls that teams can test and connects each risk decision to the evidence behind it. That gives executives, engineers and auditors a shared basis for judging where safeguards work and where the business remains exposed.

[Orion Dynamics](docs/scenario/orion-dynamics.md), a fictional payments company, provides the enterprise setting. Its teams work from the same systems, contracts and operating records. When engineering uncovers a control gap, risk leaders can assess the exposure, legal counsel can reconsider a contractual commitment, and auditors can trace the decision back to its source.

**Created and maintained by [Richard Dor](https://www.linkedin.com/in/richarddor/)** · Inspired by the **Get Hired Month** series from the [GRC Engineering Club](https://grcengclub.com/).

I am building NovaTrust around one question. What if all the Club’s projects took place inside the same company, and evidence from one project became the starting point for the next?

**[Explore NovaTrust](https://novatrust.richarddor.com/) · [14 capabilities](docs/capabilities/README.md) · [425 control decisions](data/occf/README.md) · [30 roadmap targets](docs/roadmap.md) · [MIT license](LICENSE)**

> **Plug and play, not prompt and pray!**

**Project status.** The first 14 capabilities have been accepted for the synthetic demonstration. The [roadmap](docs/roadmap.md) covers 30 targets in total. No live monitoring, production enforcement or certification is claimed.

## NovaTrust architecture

NovaTrust connects an enterprise’s commitments to the evidence that demonstrates its ability to honor them. A shared control model translates legal and regulatory obligations, contractual commitments, internal policies and risk appetite into measurable management system objectives that drive continual improvement, strengthen assurance and build trust.

By connecting operational evidence with control performance, NovaTrust enables security, engineering, legal, risk and business teams to assess exposure, make informed decisions, prioritize remediation and evaluate the effectiveness of enterprise governance.

![NovaTrust architecture. Business obligations and operating records feed a shared control model. Policy and testing produce evidence for assurance and risk decisions. The lower tiers distinguish development work from future plans.](docs/assets/visuals/architecture-map.svg)

**Available today · M01–M14.** Fourteen capabilities share Orion’s business context. Teams can scope obligations, design controls, check access and configuration, assess evidence quality and document risk. The [system design](docs/architecture/logical-architecture.md) shows how the modules fit together. The [data architecture](docs/architecture/data-architecture.md) shows how to trace evidence to its source.

**In development · M15–M27.** Work spans audit evidence reuse, continuous monitoring, customer assurance, change management, security plans, supplier risk and artificial intelligence governance. M15–M24 have defined scopes. [Agent governance](development/agent/demo.py) and [AI vendor assessment](development/vendor/README.md) have local exercises outside the first 14. [M27](docs/roadmap.md#m27-review-design) will compare AI-assisted reviews of 30 System Security Plan statements with independent human assessments to identify when a reviewer must intervene.

**Coming later · M28–M30.** Three roadmap slots remain open pending requirements.

## Start here

**[Explore the architecture](https://novatrust.richarddor.com/#map)** · **[Open the testing workbook](docs/capabilities/samples/workbook.md)** · **[Get OCCF.xlsx](data/occf/OCCF.xlsx)**

You can start in a browser. All examples use synthetic data. No cloud account or credentials are needed.

1. **Explore in your browser.** Open [NovaTrust](https://novatrust.richarddor.com/), select a component or search by module. Try [user access reviews](https://novatrust.richarddor.com/#M03) to trace an exception from the source records to the reviewer’s decision.
2. **Run with Python 3.12+.** Follow the [setup and run commands](docs/assets/visuals/README.md#run-locally) to execute ten checks, disable a departed employee’s account in memory and compare the results.
3. **See how NovaTrust is built.** A single [Python package](pyproject.toml) contains modules for distinct assurance tasks. JSON Schema checks the structure of incoming records. The explorer works online and offline using HTML, CSS and JavaScript.
4. **Explore the assurance frameworks.** See how [SOC 2 readiness](https://novatrust.richarddor.com/#M02) and [payment card security scoping](https://novatrust.richarddor.com/#M07) draw on common controls while keeping their evidence requirements distinct.

> **Work offline.** Open [Community Preview releases](https://github.com/richard-dor/novatrust/releases) and download **NovaTrust-Community-Preview.zip** from the latest preview’s assets. Extract the ZIP and open **START-HERE.html**. The release notes include the checksum. GitHub’s **Code → Download ZIP** contains the source tree.

## What you can work with

Open a module to review the work and its supporting evidence. The final column identifies the corresponding Get Hired Month projects. See the [verification notes](docs/capabilities/verification.md) for the scope of each exercise.

| Domains | Modules | Get Hired Month Reference |
|---|---|---|
| Assurance fundamentals | [M01 ITGC testing](docs/show-the-work/GHM-1_%5BNovaTrust%20M1%5D/README.md) · [M02 SOC 2 readiness](docs/show-the-work/GHM-2_%5BNovaTrust%20M2%5D/README.md) · [M03 Access reviews](docs/show-the-work/GHM-3_%5BNovaTrust%20M3%5D/README.md) · [M04 Evidence requests](docs/show-the-work/GHM-4_%5BNovaTrust%20M4%5D/README.md) · [M05 Risk register](docs/show-the-work/GHM-5_%5BNovaTrust%20M5%5D/README.md) | #01–05 |
| Business decisions | [M06 Cyber risk memo](docs/show-the-work/GHM-6_%5BNovaTrust%20M6%5D/README.md) · [M07 Payment scoping](docs/show-the-work/GHM-7_%5BNovaTrust%20M7%5D/README.md) · [M08 Contract terms](docs/show-the-work/GHM-8_%5BNovaTrust%20M8%5D/README.md) | #06–08 |
| Controls and monitoring | [M09 Offline monitoring](docs/show-the-work/GHM-9_%5BNovaTrust%20M9%5D/README.md) · [M10 Control catalog](docs/show-the-work/GHM-10_%5BNovaTrust%20M10%5D/README.md) · [M11 Common controls](docs/show-the-work/GHM-11_%5BNovaTrust%20M11%5D/README.md) | #09–11 |
| Engineering | [M12 Policy simulation](docs/show-the-work/GHM-12_%5BNovaTrust%20M12%5D/README.md) · [M13 Cross-source checks](docs/show-the-work/GHM-13_%5BNovaTrust%20M13%5D/README.md) · [M14 Evidence quality](docs/show-the-work/GHM-14_%5BNovaTrust%20M14%5D/README.md) | #12–14 |

## Orion Common Control Framework

The **Orion Common Control Framework (OCCF)** is Orion’s register of which safeguards it needs, why each belongs in scope and who should review it. It gives teams a common starting point when a customer contract, a security standard and an internal risk assessment ask for similar protections.

For example, two reviewers might both ask how Orion removes access when someone leaves. Start with the same access review. Check whether the systems, people and dates match both requests before reusing the evidence. If the scope differs, record what still needs testing.

The public register contains 425 inclusion decisions across nine operating areas. Orion classified 100 as mandatory, adopted 44 voluntarily and selected 281 in response to risk. All 425 await individual review. The register tracks scope. Test results are recorded separately.

[Open the OCCF workbook](data/occf/OCCF.xlsx) · [Browse the register as CSV](data/occf/occf.csv) · [How to read the decisions](data/occf/README.md)

## Go deeper

- [Enterprise blueprint](docs/architecture/enterprise-blueprint.md) · How Orion organizes its people, systems and responsibilities.
- [System context](docs/architecture/system-context.md) · [Data flows](docs/architecture/data-architecture.md) · [Security boundaries](docs/architecture/security-and-trust-boundaries.md)
- [Engineering guide](docs/assets/visuals/README.md) · Model validation, architecture decisions and visual maintenance.
- [Contributing](.github/CONTRIBUTING.md) · [Report a security issue](.github/SECURITY.md) · [Change history](docs/CHANGELOG.md)

## License

Original project material is available under the [MIT license](LICENSE). Third-party materials retain their own terms. NovaTrust is an independent community project. All enterprise data is fictional.

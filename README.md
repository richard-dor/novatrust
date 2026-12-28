![NovaTrust — Enterprise assurance, from evidence to retest](docs/assets/visuals/nova.gif)

# NovaTrust — An Enterprise Assurance System

NovaTrust is an open-source system for engineering **governance, risk and compliance (GRC)** across an enterprise. It connects the promises a company makes to customers with the systems it operates, the controls it relies on and the evidence behind its decisions.

In [Orion Dynamics](docs/scenario/orion-dynamics.md), a fictional payments company, a single finding can change a risk assessment, a contract negotiation and the answer a customer receives. Follow those connections across security, engineering, legal and audit, then test what changes when a team fixes the problem.

**Created and maintained by [Richard Dor](https://www.linkedin.com/in/richarddor/)** · Inspired by the **Get Hired Month** series from the [GRC Engineering Club](https://grcengclub.com/).

I built NovaTrust around one question. What if all the Club’s projects took place inside the same company, and evidence from one project became the starting point for the next?

**[14 capabilities](docs/capabilities/README.md) · [425 control decisions](data/occf/README.md) · [30 roadmap targets](docs/roadmap.md) · [MIT license](LICENSE)**

## Start here

**[Explore the architecture](docs/assets/diagrams/architecture.svg)** · **[Open the testing workbook](docs/capabilities/samples/workbook.md)** · **[Get OCCF.xlsx](data/occf/OCCF.xlsx)**

You can start in a browser. All examples use synthetic data. No cloud account or credentials are needed.

1. **Explore in your browser.** Open the [interactive explorer](docs/assets/visuals/explorer.html) on GitHub and choose **Download raw file**. Open the saved HTML and select **Retest A01**.
2. **Use the workpapers.** Compare the [access findings](docs/capabilities/samples/access.md) with the [evidence requests](docs/capabilities/samples/requests.md) and [risk register](docs/capabilities/samples/risks.md). The CSV files are in the [samples folder](https://github.com/richard-dor/novatrust/tree/main/docs/capabilities/samples).
3. **Run with Python 3.12+.** Follow the commands below to execute ten checks, disable a departed employee’s account in memory and compare the results.

> **Community Preview** · Use the individual files above today. **Code → Download ZIP** gives you the source tree. The separate Community Preview ZIP with **START-HERE.html** is awaiting release.

## Operation Customer Trust

**Can Orion support the security commitments in a new customer contract?** Sales needs an answer. Legal needs to know which terms Orion can accept. Security and engineering need to show what the controls actually did. The assurance team brings those views together.

![Orion connects customer commitments and system records through control tests, evidence review, risk decisions and remediation. The retest feeds back into the customer response.](docs/assets/visuals/customer-trust.svg)

[Open the architecture animation](docs/assets/visuals/customer-trust.svg) · [Explore the system design](docs/architecture/logical-architecture.md) · [Inspect the evidence](docs/capabilities/samples/requests.md)

1. **Define the promise.** Start with the [contract terms](docs/capabilities/M08.md). Identify the systems in scope and the controls that support each commitment.
2. **Test the operating evidence.** Join workforce records with account permissions. Compare cloud settings with storage requirements. Keep missing evidence visible.
3. **Decide what Orion can say.** A former employee still has access. A privileged account lacks approval. The evidence store permits public reads. Audit retention remains unproven. Trace the findings into the [risk register](docs/capabilities/samples/risks.md) before promising a customer that every control works.
4. **Fix and retest.** Disable the former employee’s account in the simulation. Six passes become seven. Two failures and one unknown remain. The reviewer can now explain exactly which claim changed and which commitments still need work.

[Watch the ten checks change](docs/assets/visuals/retest.gif) · [Compare the access findings](docs/capabilities/samples/access.md)

## What you can work with

Each row connects a NovaTrust guide to the **Get Hired Month (GHM)** project that inspired it. The examples share Orion’s synthetic records. The [verification notes](docs/capabilities/verification.md) explain how far each exercise goes.

| Domain | Guides and exercises | Get Hired Month project |
|---|---|---|
| Assurance | [M01 · IT general controls testing](docs/capabilities/M01.md) | **#01** · Testing workbook |
| Assurance | [M02 · System and Organization Controls 2 (SOC 2) readiness](docs/capabilities/M02.md) | **#02** · 30-day readiness kit |
| Identity | [M03 · User access reviews](docs/capabilities/M03.md) | **#03** · Access review automation |
| Audit | [M04 · Evidence requests](docs/capabilities/M04.md) | **#04** · Auditor request tracker |
| Risk | [M05 · Enterprise risk register](docs/capabilities/M05.md) | **#05** · Fintech risk assessment |
| Risk | [M06 · Cyber risk memo](docs/capabilities/M06.md) | **#06** · Underwriting from a 10-K |
| Compliance | [M07 · Payment security scoping](docs/capabilities/M07.md) | **#07** · Payment Card Industry Data Security Standard and SOC 2 overlap |
| Legal | [M08 · Security terms and negotiation](docs/capabilities/M08.md) | **#08** · Contract playbook |
| Cloud security | [M09 · Offline monitoring](docs/capabilities/M09.md) | **#09** · Continuous monitoring in Amazon Web Services |
| Control design | [M10 · Machine-readable control catalog](docs/capabilities/M10.md) | **#10** · Automated catalog validation |
| Control design | [M11 · Orion Common Control Framework](data/occf/README.md) | **#11** · One control, many frameworks |
| Engineering | [M12 · Policy simulation](docs/capabilities/M12.md) | **#12** · Policy checks in delivery pipelines |
| Engineering | [M13 · Cross-system data checks](docs/capabilities/M13.md) | **#13** · Compliance data pipeline |
| Evidence | [M14 · Evidence quality and ranking](docs/capabilities/M14.md) | **#14** · Evidence system design |

## Orion Common Control Framework

The **Orion Common Control Framework (OCCF)** is Orion’s register of which safeguards it needs, why each belongs in scope and who should review it. It gives teams a common starting point when a customer contract, a security standard and an internal risk assessment ask for similar protections.

For example, two reviewers might both ask how Orion removes access when someone leaves. Start with the same access review. Check whether the systems, people and dates match both requests before reusing the evidence. If the scope differs, record what still needs testing.

The public register contains **425 inclusion decisions** across nine operating areas. Orion classified 100 as mandatory, adopted 44 voluntarily and selected 281 in response to risk. All 425 await individual review. The register tracks scope. Test results are recorded separately.

[Open the OCCF workbook](data/occf/OCCF.xlsx) · [Browse the register as CSV](data/occf/occf.csv) · [How to read the decisions](data/occf/README.md)

**Project status.** The first 14 capabilities have been accepted for the synthetic demonstration. The [roadmap](docs/roadmap.md) covers 30 targets in total. No live monitoring, production enforcement or certification is claimed.

## Run Operation Customer Trust

Download and extract the source tree from **Code → Download ZIP**, or clone this repository. From the folder containing pyproject.toml, use Python 3.12+. Run these commands in a macOS or Linux terminal.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m pip check
python -m unittest discover -s tests -v
novatrust
novatrust --remediate --output outputs/after
```

Each command prints a unique `Reports:` directory under its output root. Compare
`results.json` and `results.md` in those two directories. The second run disables A01 in memory. The package includes the synthetic records. Reinstall after editing the source tree.

```text
PASS=6 FAIL=3 UNKNOWN=1 CTL01=FAIL storage=BLOCK
PASS=7 FAIL=2 UNKNOWN=1 CTL01=PASS storage=BLOCK
```

A successful run exits 0 even with findings. Invalid inputs exit 2. Use only the directory printed
by the successful invocation. Previous runs and legacy root files are historical.
Supply synthetic v2 scenarios and the supported scanner sample with `--scenario PATH` and `--prowler PATH`.
See [slice evidence and boundaries](docs/engineering/nvt-5.md) for the control
assumptions, framework mappings, scanner contract and remaining release gates.

## Go deeper

- [Enterprise blueprint](docs/architecture/enterprise-blueprint.md) · How Orion organizes its people, systems and responsibilities.
- [System context](docs/architecture/system-context.md) · [Data flows](docs/architecture/data-architecture.md) · [Security boundaries](docs/architecture/security-and-trust-boundaries.md)
- [Engineering guide](docs/assets/visuals/README.md) · Model validation, architecture decisions and visual maintenance.
- [Contributing](.github/CONTRIBUTING.md) · [Report a security issue](.github/SECURITY.md) · [Change history](docs/CHANGELOG.md)

## License

Original project material is available under the [MIT license](LICENSE). Third-party materials retain their own terms. NovaTrust is an independent community project. All enterprise data is fictional.

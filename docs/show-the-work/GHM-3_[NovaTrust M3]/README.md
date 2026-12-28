# User Access Review Automation

**NovaTrust · M03 · Get Hired Month #03** | [Original job posting](https://jobs.ashbyhq.com/Crusoe/3e15d534-589e-4efb-a829-75ab86d70034)

*Identity and access management · IT general controls · Audit evidence*

A former operator at Orion Dynamics still had an enabled identity account after their GitHub account was disabled. A reviewer looking only at GitHub could have closed the departure review too soon. Across three systems, the automated review flagged four of six accounts for investigation. All three system owners still need to record their decisions.

[Read the findings](artifacts/findings.md) · [Inspect the workpaper](artifacts/workpaper.md) · [Review the packets](artifacts/packets.md) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Crusoe · Senior GRC Analyst.** The role calls for user access reviews and audit evidence supporting the information technology controls behind financial reporting. The GRC Engineering Club’s Get Hired Month project asks for a repeatable way to find questionable access and prepare a review packet for each system.

This case uses synthetic records from Orion Dynamics, a fictional payments company. It illustrates a control relevant to Sarbanes–Oxley (SOX) assessments. It makes no claim about Crusoe’s systems or Orion’s compliance.

## 02. Business problem and requirements

At quarter close, a system owner needs to answer two questions. Does every enabled account belong to someone who still needs access? Can the owner substantiate each administrative privilege?

The first pass checks for accounts without a matching workforce record, enabled accounts held by former staff and elevated access without confirmed approval. A reviewer must still assess business need, resolve exceptions and sign the decision for each system.

## 03. Solution overview

I built a Python review that compares a human resources roster with three sets of account records. One command produces a JSON report with a separate packet for Amazon Web Services (AWS), GitHub and the identity provider. Each packet contains every account examined, its exception codes, reconciled counts and blank sign-off fields.

The [exception register](artifacts/exceptions.csv) and [review sheets](artifacts/packets.md) present the same findings for human review. They are companion documents prepared from the output. The command itself prints JSON.

## 04. Architecture and design decisions

![Three system exports are reconciled against one workforce roster. Six accounts produce four exceptions and three unsigned packets.](artifacts/system.svg)

An account number is meaningful only inside its source system. GitHub A01 belongs to a security engineer. Identity provider A01 belongs to a former operator. The review keeps the system and account together, then uses the person identifier to look up employment status.

The approval field also needs context. A recorded negative answer calls for a privilege decision. An empty field calls for evidence. Combining them would give the reviewer the wrong next step.

## 05. Deliverables and evidence

| Artifact | What to inspect |
|---|---|
| [Findings and recommended actions](artifacts/findings.md) | The decision for each of the four flagged accounts and the evidence needed to close it |
| [Exception register · CSV](artifacts/exceptions.csv) | One row per flagged account, with a proposed owner and follow-up |
| [Control workpaper](artifacts/workpaper.md) | Population, criteria, procedure and limits of the conclusion |
| [Three review sheets](artifacts/packets.md) · [Original output · JSON](artifacts/quarterly.json) | Every account examined and the outstanding decisions |
| [Separate retest note](artifacts/retest.md) · [Retest data · CSV](artifacts/access.csv) | How a simulated correction changes one finding in a different sample |
| [Account records](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/data/quarterly-access.json) · [Workforce roster](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/data/orion.json) | The source records behind each match |
| [Review logic](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/quarterly.py) · [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_quarterly.py) | Exception rules, input checks and handling of corrected records |

## 06. How to explore and reproduce

**In a browser.** Open the [review sheets](artifacts/packets.md) and find person P012 in GitHub and the identity provider. Compare the enabled fields. Then open the [findings](artifacts/findings.md) to see what the reviewer should request before closing the departure.

**With Python.** Use Git, Python 3.12 and a POSIX shell. The commands below create a fresh checkout of the [reviewed revision](https://github.com/richard-dor/novatrust/commit/d9033bb3927e010fc9552292056f839f0948bc3c). Installation requires internet access. The review runs locally without cloud credentials.

```sh
git clone https://github.com/richard-dor/novatrust.git
cd novatrust
git checkout --detach d9033bb3927e010fc9552292056f839f0948bc3c
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation --no-deps .
```

Generate all three packets in one report, then verify the result.

```sh
python -m novatrust.quarterly > quarterly-review.json
python -m unittest discover -s tests -p 'test_quarterly.py'
```

Compare the report with the [reference output](artifacts/quarterly.json). Expect two accounts in each system, flagged counts of 1, 1 and 2 respectively, and six passing tests. The input records are normalized examples. The command does not connect to a live account directory.

## 07. Results and business value

| System | Examined | Flagged | Decision required |
|---|---:|---:|---|
| AWS | 2 | 1 | Establish who owns an enabled account |
| GitHub | 2 | 1 | Resolve an administrative grant marked unapproved |
| Identity provider | 2 | 2 | Investigate a former employee’s access and obtain missing approval evidence |
| **Total** | **6** | **4** | **Three system reviews awaiting sign-off** |

The immediate decision is to keep the review open. The account comparison identifies where to investigate first and gives each owner a defined evidence request. The small synthetic population cannot establish an enterprise exception rate or a time-saving estimate.

## 08. Production considerations

For a live quarterly control, first establish which systems can affect financial reporting. Obtain complete, dated exports directly from those systems, verify independent totals and reconcile them to employment changes at the same cutoff. Assign service accounts to accountable owners and review them under separate criteria.

Require reviewers to document business need and resolve conflicts of interest. Retain signed decisions, change records and fresh evidence of remediation with restricted access. A run on one date cannot establish that the control operated throughout a quarter.

## 09. Lessons learned

I found the most useful evidence in the two records for P012. GitHub showed the account as disabled. The identity provider showed it as enabled. If I had reduced those records to one status per person, the result would have depended on which record I kept.

I also learned to preserve the difference between a negative answer and a missing one. For P005, one system records that approval was absent and another leaves the field blank. The distinction changes both the question I would ask and the evidence I would accept.

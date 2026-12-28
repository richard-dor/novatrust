# SOC 2 Readiness and the First 30 Days

**NovaTrust · M02 · Get Hired Month #02** | [Original job posting](https://ats.rippling.com/workstreet/jobs/daa7b615-ad3b-455f-b50b-fa6d80ab976b)

*Service assurance · Policy design · Customer communication*

Shift Orchard’s sales lead needs a response to a customer asking for a SOC 2 report. The company has a proposed security program and no issued report. The first month is designed to give leadership a credible account of what is ready, what needs evidence and what it can tell the customer.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Workstreet · GRC Analyst I, Special Programs.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to turn a new client kickoff into a defensible first month of SOC 2 preparation.

Shift Orchard is a fictional client. The Orion example uses a separate set of synthetic records. The employer supplied no operational data.

## 02. Business problem and requirements

A 40-person scheduling company handles staff names and shift preferences. Before making a renewal commitment, leadership needs to agree which services matter, who owns each control and what evidence will support a readiness decision.

## 03. Solution overview

I built a 30-day plan for Shift Orchard, a fictional software provider. Ten policy proposals feed a tracker and a five-minute leadership briefing. A separate Orion Dynamics case shows how existing evidence can constrain a customer response.

## 04. Architecture and design decisions

![10 policy proposals → 30 planned actions → Renewal briefing. A readiness plan supports a conversation, not an audit opinion.](artifacts/system.svg)

The same control identifiers appear in both cases as a common vocabulary. Each company has its own records. Shift Orchard cannot claim a control operated because Orion has a test result for it.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Readiness decision for a customer renewal](artifacts/workpaper.md) | Open the tracker at days 1, 11 and 21. |
| [Security readiness kickoff](artifacts/kickoff.md) | Follow the opening discussion with the customer team |
| [Facilitator’s decision record](artifacts/notes.md) | Capture decisions and unresolved questions |
| [Security policy register for approval](artifacts/policies.md) | Review proposed responsibilities and supporting records |
| [tracker.csv](artifacts/tracker.csv) | Check proposed dates and accountable owners |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_readiness.py) | Inspect the checks on the reference example |

## 06. How to explore and reproduce

**In a browser.** Open the tracker at days 1, 11 and 21. Follow the exit control from design through evidence collection to independent review. Check the policy register for the evidence the reviewer should expect.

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

Run the reference checks from the repository root. These verify the underlying example. The written recommendations require human review.

~~~sh
python -m unittest discover -s tests -p 'test_readiness.py'
~~~

## 07. Results and business value

All 30 activities are planned. The sales team can describe the preparation effort and offer a scope discussion. It has no basis to represent that an examination has concluded.

## 08. Production considerations

Confirm the proposed service boundary and provider responsibilities with an independent auditor. Obtain policy approvals, actual operating records and a recorded briefing. No five-minute recording or issued report accompanies the plan.

## 09. Lessons learned

A kickoff becomes more useful when it ends with an owner and a specific record to collect. I kept readiness milestones separate from the claims sales can make at renewal.

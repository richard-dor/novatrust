# Policy Checks for Storage Changes

**NovaTrust · M12 · Get Hired Month #12** | [Original job posting](https://job-boards.greenhouse.io/xai/jobs/5198194007)

*Policy as code · Change review · Exception expiry*

A proposed storage change permits public reads. The policy blocks it, permits a narrow exception for one day and blocks the same proposal again when the exception expires. The underlying configuration never changes.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**XAI · Security Engineer, GRC Fintech and Financial Services.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to apply policy before a proposed deployment and prove how a time-limited exception behaves.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

A change reviewer must distinguish a compliant proposal from a temporary decision to tolerate a specific deviation. A stale exception must not authorize a later deployment.

## 03. Solution overview

I evaluated one fictional proposal against rules for visibility, encryption and logging. Three results show the original block, a time-limited exception and the block after expiry.

## 04. Architecture and design decisions

![Public read proposed → One-day exception → Block reinstated. Expiry changes the decision without changing the proposal.](artifacts/system.svg)

The exception applies to a particular proposal and rule. Encryption and logging remain mandatory throughout. Binding the decision to the proposal prevents an unrelated change from inheriting the same exception.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Storage change decision record](artifacts/workpaper.md) | Compare the three decision records. |
| [plan.json](artifacts/plan.json) | Check rule outcomes and the proposal digest at each date |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_plan.py) | Inspect the checks on the reference example |
| [Implementation](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/plan.py) | Follow the decision logic |

## 06. How to explore and reproduce

**In a browser.** Compare the three decision records. Check the proposal digest, CTL04 result and assessment date. Then inspect CTL03 and CTL05 to confirm that their outcomes remain unchanged.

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
python -m novatrust.plan
python -m unittest discover -s tests -p 'test_plan.py'
~~~

## 07. Results and business value

The exception changes the decision for one rule on 15 December. On 16 December it no longer applies. No cloud resource was modified and no deployment was authorized.

## 08. Production considerations

Bind approvals to authenticated identities, a trusted clock, the target account and the exact deployment plan. Recheck at deployment time. The local simulation does not establish that a real pull request was blocked.

## 09. Lessons learned

A successful program exit only told me the simulation ran. A delivery pipeline would have to read the decision and enforce it before a block could protect an environment.

# Negotiating Security Commitments

**NovaTrust · M08 · Get Hired Month #08** | [Original job posting](https://remoteok.com/remote-jobs/remote-staff-compliance-engineer-livekit-1138183)

*Customer assurance · Contract review · Legal escalation*

A customer asks for unlimited log retention and direct access to security records. Agreeing could create obligations Orion cannot meet without compromising other customers’ information. The playbook gives sales a way to keep the renewal moving while legal and technical owners assess the request.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**LiveKit · Staff Compliance Engineer.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to give sales usable responses to customer security terms and clear routes for exceptions.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

Sales needs to distinguish wording it can discuss from commitments that require technical validation, counsel review or an authorized exception. The differences matter most under a renewal deadline.

## 03. Solution overview

I prepared 15 proposed negotiating positions and two worked redlines. Each position identifies an opening response, a fallback, a reason to stop and an accountable reviewer.

## 04. Architecture and design decisions

![15 positions → 2 worked redlines → Owner and legal review. Retention duration and access rights require different evidence.](artifacts/system.svg)

A single clause can combine several decisions. Retention concerns duration and storage. Audit access concerns disclosure and tenant isolation. Separating them lets the correct owner verify each promise.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Security terms negotiation playbook](artifacts/workpaper.md) | Compare S06 with S09. |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_playbook.py) | Inspect the checks on the reference example |

## 06. How to explore and reproduce

**In a browser.** Compare S06 with S09. Then read the first redline and identify the missing schedule and isolation evidence. Repeat with recovery and incident notice in the second example.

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
python -m unittest discover -s tests -p 'test_playbook.py'
~~~

## 07. Results and business value

The account team can route four disputed terms to specific decision makers and explain what evidence would permit a response. The sample language has no legal approval.

## 08. Production considerations

Reconcile each commitment with the service description, applicable law and obligations already in force. Keep customer drafts in the restricted deal record and require counsel and authorized signatory review.

## 09. Lessons learned

I found that a small wording change could create a new technical obligation. Asking which record would prove performance exposed vague promises before they reached signature.

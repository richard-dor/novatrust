# Fintech Risk Assessment and Onboarding Decision

**NovaTrust · M05 · Get Hired Month #05** | [Original job posting](https://jobs.lever.co/clearcapital/0383fd4f-aedf-4af4-8165-1976d594539e)

*Enterprise risk · Treatment priorities · Risk acceptance*

Orion Dynamics has encryption in place, but its evidence store still allows public access. The risk committee has to decide whether that exposure should delay customer onboarding. The register ranks five scenarios and identifies the evidence needed to reconsider the decision.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Clear Capital · GRC Security Analyst.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to assess risk, judge the control response and explain which exposures affect a fintech decision.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

A list of failed checks does not tell a committee which decision to defer. Each finding needs a plausible consequence, an accountable owner and a defensible estimate of the risk remaining today.

## 03. Solution overview

I connected five scenarios to ten control observations. The decision paper identifies the highest exposure and separates the work needed to reduce it from the authority to accept it.

## 04. Architecture and design decisions

![5 scenarios → Score current exposure → Hold onboarding. R2 remains at 20 out of 25 despite encryption.](artifacts/system.svg)

The register credits controls only when they change the scenario. Encryption can protect stored data while an authorized service still returns readable content through a public path. The two observations therefore remain visible together.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Enterprise risk assessment](artifacts/workpaper.md) | Compare R1 and R2 in the register. |
| [Customer onboarding decision](artifacts/decision.md) | Read the onboarding recommendation and conditions |
| [risks.csv](artifacts/risks.csv) | Check ratings, owners and treatment priorities |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_wave.py) | Inspect the checks on the reference example |

## 06. How to explore and reproduce

**In a browser.** Compare R1 and R2 in the register. Both start at 20. Follow E13 and E14 to see why R2 remains at 20 even though encryption passed.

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
python -m unittest discover -s tests -p 'test_wave.py' -k risk_traceability
~~~

## 07. Results and business value

R2 ranks first at 20 out of 25, followed by R1 at 16. The proposed decision is to hold onboarding and require access verification before reconsideration. No acceptance has been signed.

## 08. Production considerations

Calibrate the scales to approved risk appetite and incident history. Require a named risk authority, review date and documented rationale for any residual exposure the business accepts.

## 09. Lessons learned

I found that a passing encryption check was easy to overvalue. Tracing the path a reader could take to the data made the remaining exposure much clearer.

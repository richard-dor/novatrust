# Cyber Underwriting and Renewal Conditions

**NovaTrust · M06 · Get Hired Month #06** | [Original job posting](https://speedrun-talent-network.com/jobs/graduate-consulting-analyst-cyber-risk-and-regulatory-compliance-marsh-e9bd2a22)

*Cyber risk · Loss scenarios · Disclosure analysis*

An underwriter considering more favorable terms for Orion Dynamics has evidence of retained access, public storage and uncertain log retention. The recommendation is to defer the concession until the applicant answers three specific questions. A separate rubric shows how to assess public disclosures.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Marsh · Graduate / Consulting Analyst, Cyber Risk and Regulatory Compliance.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to translate technical risk and public disclosures into an executive recommendation with a consistent comparison method.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

A renewal decision needs a plausible path from a technical weakness to a loss. It also needs a clear account of what additional evidence would change the recommendation.

## 03. Solution overview

I translated the synthetic control record into an underwriting memorandum. I also prepared a six-dimension rubric for comparing two companies’ annual disclosures. The rubric is unscored because no filing pair has been verified.

## 04. Architecture and design decisions

![5 risk scenarios → Trace potential losses → 3 renewal conditions. The comparison rubric remains unscored.](artifacts/system.svg)

The memorandum evaluates potential loss pathways. The rubric evaluates the specificity of public statements. Keeping them separate prevents detailed corporate reporting from being mistaken for proof that a control works.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Cyber renewal memorandum](artifacts/workpaper.md) | Read the renewal conditions first. |
| [Public filing comparison worksheet](artifacts/rubric.md) | Compare six disclosure dimensions and scoring criteria |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_underwriting.py) | Inspect the checks on the reference example |

## 06. How to explore and reproduce

**In a browser.** Read the renewal conditions first. Trace R3 to event capture and retention, then check what the disclosure rubric would require before comparing two issuers.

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
python -m unittest discover -s tests -p 'test_underwriting.py'
~~~

## 07. Results and business value

The memo gives an underwriter three conditions for reconsideration. No premium, expected loss or issuer ranking follows from this fictional case. The requested public filing comparison remains outstanding.

## 08. Production considerations

Use matched fiscal periods, preserve primary filing references and verify material changes through a common cutoff. Obtain claims history, dependency concentrations and policy terms before making a pricing recommendation.

## 09. Lessons learned

I could explain how missing history might increase investigation costs without being able to put a credible price on it. I kept that uncertainty visible in the recommendation.

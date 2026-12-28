# Payment Scope and Evidence Reuse

**NovaTrust · M07 · Get Hired Month #07** | [Original job posting](https://apply.workable.com/j/EF21EBA22E)

*Payment security · Service boundaries · Audit planning*

A bookshop redirects customers to a payment provider. It still controls where the browser goes. That distinction changes which systems deserve review and which evidence the merchant can collect once for two assurance requests.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Euronet · Security GRC Analyst.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to define the payment boundary and identify which PCI and SOC 2 evidence requests can be combined.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

The merchant wants to reduce duplicate work across the Payment Card Industry Data Security Standard (PCI DSS) and SOC 2. The team must first establish who handles payment data and who can change the checkout journey.

## 03. Solution overview

I traced a purchase across the browser, merchant and provider, then compared six pairs of evidence requests. For each pair, the collection plan records why one submission may suffice or why separate records are needed.

## 04. Architecture and design decisions

![6 evidence pairs → 3 possible shared sets → 9 proposed requests. Shared collection still requires separate assessment judgments.](artifacts/system.svg)

A shared control name is a weak basis for reuse. The people, systems, period and procedure must align. A workforce login record cannot establish how a provider authenticates its own administrators.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Checkout scope and evidence collection plan](artifacts/workpaper.md) | Follow the redirect and return paths in the scope note. |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_checkout.py) | Inspect the checks on the reference example |

## 06. How to explore and reproduce

**In a browser.** Follow the redirect and return paths in the scope note. Compare the departure evidence for CTL01 with the distinct authentication populations for CTL06.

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
python -m unittest discover -s tests -p 'test_checkout.py'
~~~

## 07. Results and business value

Three potential shared collections reduce twelve planned requests to nine if both reviewers agree. The 25% reduction is a projection. No assessor has approved the scope or measured actual savings.

## 08. Production considerations

Confirm the integration with the provider and acquiring bank. Validate actual data flows, scripts and administrative paths, and obtain agreement on evidence reuse for each assessment period.

## 09. Lessons learned

I expected the payment page to define the boundary. Tracing who could change its destination brought the deployment and identity systems back into the review.

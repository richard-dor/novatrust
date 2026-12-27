# GHM 7 · NovaTrust M7 | Checkout scope and evidence reuse

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Euronet, Security GRC Analyst**  
[Original job posting](https://apply.workable.com/j/EF21EBA22E)  
Get Hired Month · Project 7

## 2. What the job asks for

Define the payment boundary and identify which PCI and SOC 2 evidence requests can be combined.

## 3. What I built

I traced the redirect to a hosted payment page, documented scope decisions and compared six control pairs. Three shared collections could reduce twelve requests to nine.

- [Payment flow, scope memo and overlap matrix](artifacts/workpaper.md)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_checkout.py)

**Evidence boundary.** The diagram, rationale and matrix are available. The 25% reduction is a proposal pending scope review.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m unittest discover -s tests -p 'test_checkout.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Buyer browser · Merchant checkout · Hosted payment · Status callback · Scope matrix](artifacts/system.svg)

## 5. Defensible business value

The audit lead can focus duplicate-collection discussions on three concrete pairs and retain independent testing elsewhere.

## 6. Real-world production considerations

Confirm redirect integrity, provider responsibilities and callback authentication. Have the assessor validate each exclusion.

## 7. Lessons learned

An opaque payment reference limits what the merchant stores. It still leaves a way to redirect a buyer to the wrong destination.

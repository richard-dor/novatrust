# GHM 6 · NovaTrust M6 | Cyber underwriting

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Marsh, Graduate / Consulting Analyst, Cyber Risk and Regulatory Compliance**  
[Original job posting](https://speedrun-talent-network.com/jobs/graduate-consulting-analyst-cyber-risk-and-regulatory-compliance-marsh-e9bd2a22)  
Get Hired Month · Project 6

## 2. What the job asks for

Translate technical risk and public disclosures into an executive recommendation with a consistent comparison method.

## 3. What I built

I wrote a fictional renewal memo and a two-issuer scoring rubric. My recommendation is to defer favorable terms pending evidence on access, storage and investigation readiness.

- [Renewal decision memo](artifacts/workpaper.md)
- [Two-issuer disclosure rubric](artifacts/rubric.md)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_underwriting.py)

**Evidence boundary.** Both issuer columns remain unscored. The fictional memo cannot substitute for applying the rubric to two actual filings.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m unittest discover -s tests -p 'test_underwriting.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Risk register · Disclosure rubric · Underwriting review · Renewal conditions · Evidence requests](artifacts/system.svg)

## 5. Defensible business value

An underwriter can name the evidence that would change the renewal decision before asking for more data.

## 6. Real-world production considerations

Pin filings and amendments to a common date, verify loss disclosures and have another analyst challenge scoring.

## 7. Lessons learned

One storage control passed while another failed. Averaging them would have obscured the condition that mattered to renewal.

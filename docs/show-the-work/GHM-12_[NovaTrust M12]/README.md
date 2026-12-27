# GHM 12 · NovaTrust M12 | Storage policy gate

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**XAI, Security Engineer, GRC Fintech and Financial Services**  
[Original job posting](https://job-boards.greenhouse.io/xai/jobs/5198194007)  
Get Hired Month · Project 12

## 2. What the job asks for

Apply policy before a proposed deployment and prove how a time-limited exception behaves.

## 3. What I built

I replayed a public storage proposal through a block, a narrowly scoped fictional exception and a renewed block at expiry.

- [Change policy and expiry sequence](artifacts/workpaper.md)
- [Three change decisions](artifacts/plan.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_plan.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/plan.py)

**Evidence boundary.** The local evaluator demonstrates the sequence. No real blocked PR, independent approval or enforced deployment gate is evidenced.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m novatrust.plan
python -m unittest discover -s tests -p 'test_plan.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Storage proposal · Dated exception · Policy evaluation · Block change · Scoped exception](artifacts/system.svg)

## 5. Defensible business value

Owners can see exactly when a temporary decision stops permitting the change.

## 6. Real-world production considerations

Bind decisions to the plan digest and authoritative time. Have CI enforce the outcome rather than trusting a demo process exit code.

## 7. Lessons learned

The demonstration exits successfully even when the policy blocks. A pipeline that checks only the exit code would make the wrong decision.

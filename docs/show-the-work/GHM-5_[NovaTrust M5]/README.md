# GHM 5 · NovaTrust M5 | Fintech risk register

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Clear Capital, GRC Security Analyst**  
[Original job posting](https://jobs.lever.co/clearcapital/0383fd4f-aedf-4af4-8165-1976d594539e)  
Get Hired Month · Project 5

## 2. What the job asks for

Assess risk, judge the control response and explain which exposures affect a fintech decision.

## 3. What I built

I scored five scenarios and linked each to an owner and proposed treatment. Public access leaves evidence exposure at 20 out of 25 despite encryption.

- [Risk method and decision rationale](artifacts/workpaper.md)
- [Five-risk register](artifacts/risks.csv)
- [Executive decision brief](artifacts/decision.md)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_wave.py)

**Evidence boundary.** Formal residual-risk acceptance, signature and review date are outstanding.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m unittest discover -s tests -p 'test_wave.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Asset inventory · Control findings · Risk assessment · Treatment plan · Acceptance review](artifacts/system.svg)

## 5. Defensible business value

The onboarding team can prioritize closing public access before spending time on lower-rated items.

## 6. Real-world production considerations

Validate obligations with counsel, calibrate ratings against incidents and require dated acceptance with a named authority.

## 7. Lessons learned

I gave encryption no credit for stopping an authorized decryption path. The relevant question was who could read the data.

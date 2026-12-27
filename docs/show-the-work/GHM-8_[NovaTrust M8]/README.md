# GHM 8 · NovaTrust M8 | Security contract terms

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**LiveKit, Staff Compliance Engineer**  
[Original job posting](https://remoteok.com/remote-jobs/remote-staff-compliance-engineer-livekit-1138183)  
Get Hired Month · Project 8

## 2. What the job asks for

Give sales usable responses to customer security terms and clear routes for exceptions.

## 3. What I built

I drafted 15 negotiating positions and redlined fictional terms on log access, retention and related duties with reasons for each fallback.

- [Sales playbook, redlines and rationale](artifacts/workpaper.md)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_playbook.py)

**Evidence boundary.** The playbook and redlines are training examples pending legal approval.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m unittest discover -s tests -p 'test_playbook.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Customer terms · Service commitments · Clause review · Approved fallback · Legal escalation](artifacts/system.svg)

## 5. Defensible business value

Sales can distinguish a standard evidence response from a promise requiring finance or legal review.

## 6. Real-world production considerations

Bind each fallback to current service capabilities, approved schedules and an escalation owner. Retire outdated wording.

## 7. Lessons learned

A promise to retain logs and a promise to restore service need different evidence. I would negotiate them separately.

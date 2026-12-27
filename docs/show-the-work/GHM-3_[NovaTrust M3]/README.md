# GHM 3 · NovaTrust M3 | Quarterly access review

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Crusoe, Senior GRC Analyst**  
[Original job posting](https://jobs.ashbyhq.com/Crusoe/3e15d534-589e-4efb-a829-75ab86d70034)  
Get Hired Month · Project 3

## 2. What the job asks for

Reconcile workforce and account records, investigate exceptions and prepare reviewer sign-off for financially relevant systems.

## 3. What I built

I generated per-system packets with account-level findings, reconciled totals and blank sign-off fields. The quarterly control requires reviewers to dispose of exceptions and retain retest evidence.

- [Quarter-close control procedure](artifacts/workpaper.md)
- [Exception report](artifacts/access.csv)
- [Quarterly packets and blank sign-offs](artifacts/quarterly.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_quarterly.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/quarterly.py)

**Evidence boundary.** Packet generation is demonstrated. Reviewer signatures and enhanced owner acceptance remain open.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m novatrust.quarterly
python -m unittest discover -s tests -p 'test_quarterly.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![HR roster · System accounts · Identity reconciliation · Access exceptions · Review packets](artifacts/system.svg)

## 5. Defensible business value

A reviewer can see where a departed person still has access even after another system disabled them.

## 6. Real-world production considerations

Capture exports at a common cutoff, include service accounts and require signed dispositions tied to immutable snapshots.

## 7. Lessons learned

A01 and A02 meant different things in different systems. Matching on person and system prevented a disabled account from hiding an active one.

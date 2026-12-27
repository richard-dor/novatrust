# GHM 18 · NovaTrust M18 | Monthly evidence automation

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**Vercel, GRC Analyst**  
[Original job posting](https://job-boards.greenhouse.io/vercel/jobs/6102654004)  
Get Hired Month · Project 18

## 2. What the job asks for

Automate routine audit evidence collection and make retries understandable to an operator.

## 3. What I built

I ran five synthetic tasks twice. Four receipts were filed and were unchanged on retry. One missing observation stayed visible.

- [First run and retry receipts](artifacts/monthly.collect.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/04918f9361e992cc77c527fe79b69e3e0da59695/tests/test_monthly.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/04918f9361e992cc77c527fe79b69e3e0da59695/development/monthly/collect.py)

**Evidence boundary.** The Python run is documented. A non-engineer build recording and original prompt history are unavailable.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git fetch origin refs/pull/25/head
git checkout --detach 04918f9361e992cc77c527fe79b69e3e0da59695
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.monthly.collect
python -m unittest discover -s tests -p 'test_monthly.py'
```

Development snapshot · [04918f93](https://github.com/richard-dor/novatrust/commit/04918f9361e992cc77c527fe79b69e3e0da59695)

## 4. A picture is worth a thousand words

![Monthly schedule · Evidence snapshot · Receipt checks · Filed receipts · Missing evidence](artifacts/system.svg)

## 5. Defensible business value

A coordinator can rerun collection without replacing the four retained records and focus on the one missing item.

## 6. Real-world production considerations

Restrict the destination, monitor job failures and assign an escalation owner for missing or conflicting files.

## 7. Lessons learned

E11 filed successfully while the access control failed. The collection log and the control verdict answer different questions.

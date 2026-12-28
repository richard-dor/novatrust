# Cloud Control Monitoring and Collection Gaps

**NovaTrust · M09 · Get Hired Month #09** | [Original job posting](https://speedrun-talent-network.com/jobs/grc-engineer-cape-f52e2052)

*Cloud assurance · Storage security · Monitoring coverage*

One storage report contains three failures. It also leaves thirteen days without observations. A reviewer needs to respond to the configuration findings and the missing collection history as separate problems.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Cape · GRC Engineer.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to translate cloud policy into repeatable monitoring and show when a collector missed its run.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

A cloud operations lead needs to know whether the evidence store is protected and whether the monitor observed it consistently. Repeating yesterday’s result for a missing day would conceal a collection failure.

## 03. Solution overview

I combined one synthetic scanner finding with nine storage facts for the same bucket and timestamp. The report preserves a fourteen-day calendar and a separate simulation of a transport security change.

## 04. Architecture and design decisions

![10 storage checks → 1 day observed → 13 days without data. Missing days cannot establish continuing protection.](artifacts/system.svg)

Matching the asset and time prevents a reviewer from combining evidence from different snapshots. A missing day stays empty. A check whose supporting record is absent remains unknown even on a day with a report.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Storage assurance review · 15 December 2026](artifacts/workpaper.md) | Open the daily review and compare the failed retention check with the unknown restore test. |
| [monitoring.json](artifacts/monitoring.json) | Inspect the daily calendar and separate simulation |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_monitoring.py) | Inspect the checks on the reference example |
| [Implementation](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/monitoring.py) | Follow the decision logic |

## 06. How to explore and reproduce

**In a browser.** Open the daily review and compare the failed retention check with the unknown restore test. In the JSON, compare the single populated day with the separate transport simulation.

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
python -m novatrust.monitoring
python -m unittest discover -s tests -p 'test_monitoring.py'
~~~

## 07. Results and business value

Six checks passed, three failed and one was unknown. Operations has three configuration issues to investigate and a recovery record to obtain. Only one day has synthetic evidence.

## 08. Production considerations

Use approved read-only collection, independent time records and protected storage. Alert on absent collection as well as failed rules. Two weeks of live collection and a verified production repair remain outside this example.

## 09. Lessons learned

I could demonstrate a transport failure and recovery in memory. Counting that sequence as three monitored days would have made a simulation look like historical evidence.

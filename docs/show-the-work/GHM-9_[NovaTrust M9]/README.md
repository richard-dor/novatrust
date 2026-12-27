# GHM 9 · NovaTrust M9 | Cloud control monitoring

*Synthetic portfolio exercise · Public baseline*

## 1. Name the job

**Cape, GRC Engineer**  
[Original job posting](https://speedrun-talent-network.com/jobs/grc-engineer-cape-f52e2052)  
Get Hired Month · Project 9

## 2. What the job asks for

Translate cloud policy into repeatable monitoring and show when a collector missed its run.

## 3. What I built

I evaluated a synthetic storage snapshot and modeled a TLS break and recovery separately from the collection history.

- [Monitoring thresholds and daily history](artifacts/workpaper.md)
- [History and hypothetical TLS recovery](artifacts/monitoring.json)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/tests/test_monitoring.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/monitoring.py)

**Evidence boundary.** One synthetic observation and 13 empty days are visible. Two weeks of actual daily runs and a live repair remain unproven.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git checkout --detach b9dd118bf67602433a164e45bc2fdca11582b310
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m novatrust.monitoring
python -m unittest discover -s tests -p 'test_monitoring.py'
```

Reviewed source · [b9dd118b](https://github.com/richard-dor/novatrust/commit/b9dd118bf67602433a164e45bc2fdca11582b310)

## 4. A picture is worth a thousand words

![Storage settings · Collection calendar · Control monitor · Policy failures · Collection gaps](artifacts/system.svg)

## 5. Defensible business value

A dashboard reader can tell whether to investigate the resource or the collector first.

## 6. Real-world production considerations

Use a narrowly scoped reader, preserve raw observations and alert independently on missing collections.

## 7. Lessons learned

Filling a missing day with yesterday’s pass would hide an outage. I kept those days empty.

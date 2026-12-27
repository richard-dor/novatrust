# M18 · Collect five monthly evidence items

An audit coordinator needs repeatable filing and a visible list of missing
submissions. This development exercise reuses the [reference scenario](../../src/novatrust/data/orion.json)
for December 2026. It uses local Python only. No schedule, external service,
notification or live collection is enabled.

## Demonstrate a retry

From the repository root with dependencies installed, run

```sh
PYTHONPATH=src python -m development.monthly.collect
PYTHONPATH=src python -m unittest discover -s tests -p test_monthly.py
```

The first command runs twice inside a temporary directory and prints both
logs. The temporary files disappear on exit. For persistent synthetic
files use a trusted private working directory on a filesystem supporting
hard links. From the checkout root run the following commands.

```sh
root=$PWD
demo=$(mktemp -d)
cd "$demo"
PYTHONPATH="$root:$root/src" python -m development.monthly.collect --file
```

Repeat the last command to verify the retry. Both persistent runs should
return **exit 2** because the fifth item is missing. Inspect monthly-demo
inside the temporary workspace. Never use an untrusted shared directory.
Only run this exercise with synthetic repository inputs.

| Monthly task | Input | First run | Retry |
|---|---|---|---|
| Departure review | E11 | FILED | UNCHANGED |
| Encryption settings | E13 | FILED | UNCHANGED |
| Trail configuration | E15 | FILED | UNCHANGED |
| Recovery test | E19 | FILED | UNCHANGED |
| Retention evidence | E20 | MISSING | MISSING |

Each file name binds the control, observation date and evidence ID.
The [collector](collect.py) records the expected digest and the original
control outcome independently. A stale item gets no current file. Existing
different bytes or symlinks trigger a conflict. Never overwrite disputed
evidence. A task write error leaves other tasks visible. Identical logs
share one file, so this is a record of distinct outcomes rather than an
invocation counter.

When a source disappears or goes stale, check the latest task state
before using any file. A retained_path flags a pre-existing entry at
the expected name, even a dangling link. The collector leaves it untouched
and supplies no current digest. If the directory entry cannot be checked,
path_check reads UNAVAILABLE. Investigate either flag before reuse.

## What I would do differently in production

Authenticate source manifests, isolate writers, retain immutable per-run
logs and use a scheduler with an explicit retry budget. Verify that the
storage platform supports exclusive writes before relying on retries.
These controls add cost but protect original evidence during concurrent runs.

## Lessons learned

E11 files successfully while its control fails. The [tests](../../tests/test_monthly.py)
keep those outcomes independent and exercise partial write failures.
Delivery and verification remain partial. A recording, approved automation
stack, actual recurring operation and shipping remain outstanding. There
is no external automation prompt transcript for this Python exercise.

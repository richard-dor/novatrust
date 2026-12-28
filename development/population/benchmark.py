"""Run with python -m development.population.benchmark in a disposable process."""

import json
import platform
import resource
from collections import Counter
from statistics import median
from time import perf_counter

from novatrust.contracts import DATA, load
from novatrust.core import evaluate
from novatrust.identity import APPROVED, CLOCK, SEED, digest

from .evaluate import checks, summarize
from .snapshot import normalize, snapshot


def measure(bp, factor):
    start = perf_counter()
    raw = snapshot(bp, SEED, CLOCK, factor, factor) if factor else load(DATA / "orion.json")
    generated = perf_counter()
    tables = normalize(raw, bp, factor, factor) if factor else raw
    indexed = perf_counter()
    if factor:
        rows = list(checks(tables))
    else:
        rows = [(r["subject"], r["control"], r["status"]) for r in evaluate(raw)["results"]]
    evaluated = perf_counter()
    summary = summarize(rows)
    json.dumps(summary, sort_keys=True)
    done = perf_counter()
    counts = Counter(row[2] for row in rows)
    pairs = sum(counts[s] for s in ("PASS", "FAIL", "UNKNOWN"))
    return (dict(fixture=generated-start, index=indexed-generated, evaluation=evaluated-indexed,
                 report=done-evaluated, total=done-start, pairs_per_second=pairs/(done-start),
                 peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
            dict(pairs=pairs, outcomes=counts, by_test=summary,
                 counts={k: len(v) for k, v in raw.items()} if factor else {"slots": 10},
                 input_sha256=digest(raw), result_sha256=digest(rows)))


def main():
    # Process-wide limits, Linux only. Measurements exclude manifest hashing.
    resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
    resource.setrlimit(resource.RLIMIT_CPU, (240, 240))
    bp = load(APPROVED)
    print(json.dumps(dict(python=platform.python_version(), system=platform.system(),
                          seed=SEED, clock=CLOCK, blueprint=digest(bp))))
    for name, factor in {"S0": 0, **bp["scale_profiles"]}.items():
        warmup, expected = measure(bp, factor)
        samples = []
        for _ in range(5):
            run, observed = measure(bp, factor)
            if observed != expected:
                raise ValueError("non-reproducible run")
            samples.append(run)
        stats = {}
        for field in warmup:
            values = [run[field] for run in samples]
            stats[field] = dict(low=min(values), median=median(values), high=max(values))
        print(json.dumps(dict(profile=name, warmup=warmup, measurements=samples,
                              statistics=stats, **expected), sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

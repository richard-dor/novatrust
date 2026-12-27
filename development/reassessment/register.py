"""Print a synthetic inventory register with one row per expected observation pair."""

import csv
import sys
from datetime import date

from .review import compare, fixtures

FIELDS = ("module", "system", "asset", "owner", "rule", "baseline", "retest",
          "finding", "state", "due")


def rows(module, scope, first, last):
    result = compare(module, scope, first, last, date(2026, 12, 15))
    issues = {(f["asset"], f["rule"]): f for f in result["findings"]}
    snapshots = [{(r["asset"], r["rule"]): r["result"] for r in scan["records"]}
                 for scan in (first, last)]
    for asset, details in sorted(scope["assets"].items()):
        for rule in sorted(scope["rules"]):
            key = asset, rule
            before, after = (scan.get(key, "missing") for scan in snapshots)
            issue = issues.get(key)
            state = "BOTH_PASS" if before == after == "pass" else "REVIEW"
            yield (module, details["system"], asset, details["owner"], rule, before, after,
                   issue["id"] if issue else "", issue["state"] if issue else state,
                   issue["due"] if issue else "")


def export(stream):
    _, scope, first, last = fixtures()
    records = [row for module in sorted(scope)
               for row in rows(module, scope[module], first[module], last[module])]
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(FIELDS)
    writer.writerows(records)


if __name__ == "__main__":
    export(sys.stdout)

"""File synthetic observations in a trusted local directory, without replacement."""

import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path

from novatrust.contracts import DATA, load
from novatrust.core import AS_OF, evaluate

TASKS = {"CTL01": "E11", "CTL03": "E13", "CTL05": "E15", "CTL09": "E19", "CTL10": "E20"}


def encode(data):
    return (json.dumps(data, sort_keys=True, indent=2) + "\n").encode()


def publish(folder, name, payload):
    """Use an exclusive link so readers never see a partially written object."""
    target = folder / name
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as stream:
        stage = Path(stream.name)
        try:
            stream.write(payload)
            stream.close()
            try:
                os.link(stage, target)
            except FileExistsError:
                if target.is_symlink() or not target.is_file():
                    return "CONFLICT"
                with target.open("rb") as existing:
                    return "UNCHANGED" if existing.read(len(payload) + 1) == payload else "CONFLICT"
            return "FILED"
        finally:
            stage.unlink(missing_ok=True)


def collect(data, folder):
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("expected trusted output directory")
    results = {r["control"]: r for r in evaluate(data)["results"]}
    events = []
    for control, evidence in TASKS.items():
        item = data["evidence"].get(evidence)
        name = f"{control}_{AS_OF}_{evidence}.json"
        event = dict(control=control, evidence=evidence, result=results[control]["status"])
        if not item or item["value"] is None:
            event["state"] = "MISSING"
        elif item["date"] != AS_OF.isoformat():
            event["state"] = "STALE"
        else:
            payload = encode({"synthetic": True, "id": evidence, "observation": item})
            event.update(name=name, expected_sha256=hashlib.sha256(payload).hexdigest())
            try:
                event["state"] = publish(folder, name, payload)
            except OSError:
                event["state"] = "WRITE_ERROR"
        if event["state"] in ("MISSING", "STALE"):
            try:
                (folder / name).lstat()
            except FileNotFoundError:
                pass
            except OSError:
                event["path_check"] = "UNAVAILABLE"
            else:
                event["retained_path"] = name
        events.append(event)
    log = {"synthetic": True, "period": AS_OF.strftime("%Y-%m"), "tasks": events}
    key = hashlib.sha256(encode(log)).hexdigest()
    if publish(folder, f"log_{AS_OF}_{key}.json", encode(log)) == "CONFLICT":
        raise ValueError("conflicting collection log")
    return log


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", action="store_true", help="persist in monthly-demo under cwd")
    args = parser.parse_args()
    data = load(DATA / "orion.json")
    if args.file:
        folder = Path("monthly-demo")
        folder.mkdir(mode=0o700, exist_ok=True)
        log = collect(data, folder)
        print(json.dumps(log, indent=2))
        if any(e["state"] not in ("FILED", "UNCHANGED") for e in log["tasks"]):
            raise SystemExit(2)
    else:
        with tempfile.TemporaryDirectory() as folder:
            print(json.dumps([collect(data, Path(folder)) for _ in range(2)], indent=2))


if __name__ == "__main__":
    main()

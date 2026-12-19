"""Publish or verify a synthetic C2 snapshot in a trusted local directory."""

import argparse
import hashlib
import os
import tempfile
from pathlib import Path

from jsonschema import ValidationError

from .blueprint import APPROVED, HANDOFF_SHA256, require
from .contracts import load
from .identity import (
    AUTH,
    CLOCK,
    FIELDS,
    IAM,
    REG,
    SEED,
    TENANT,
    canonical,
    digest,
    generate,
    uid,
)
from .identity_validation import check, expectations, schema


def package(rows, seed):
    counts = check(rows, seed)
    files = {}
    locators = {}
    for name, records in rows.items():
        snap = uid("snapshot", [seed, CLOCK, name, digest(records)])
        files[name + ".json"] = {
            "schema_version": REG["version"],
            "source": name.split(".")[0],
            "dataset": name,
            "snapshot_id": snap,
            "tenant_id": TENANT,
            "synthetic": True,
            "observed_at": CLOCK,
            "collected_at": CLOCK,
            "scope_id": "S1/" + name,
            "coverage": "complete",
            "record_count": len(records),
            "payload_sha256": digest(records),
            "records": records,
        }
        locators[name] = {
            digest(r): [snap, f"/records/{i}"] for i, r in enumerate(records)
        }
    files["locators.json"] = locators
    files["manifest.json"] = {
        "version": "003C2-2",
        "seed": seed,
        "clock": CLOCK,
        "blueprint": HANDOFF_SHA256,
        "policy": digest([AUTH, IAM, REG]),
        "counts": counts,
        "hashes": {k: digest(v) for k, v in files.items()},
    }
    return files


def verify(folder, seed=SEED):
    require(folder.is_dir() and not folder.is_symlink(), "invalid folder")
    names = {n + ".json" for n in FIELDS} | {"manifest.json", "locators.json"}
    require({p.name for p in folder.iterdir()} == names, "incomplete snapshot")
    for path in folder.iterdir():
        require(
            not path.is_symlink()
            and path.is_file()
            and path.stat().st_size <= 8_000_000,
            "unsafe file",
        )
    rows = {n: load(folder / (n + ".json")).get("records") for n in FIELDS}
    expected = package(rows, seed)
    for name, obj in expected.items():
        require(
            (folder / name).read_bytes() == canonical(obj), "metadata or hash mismatch"
        )
    return expected["manifest.json"]


def publish(folder, seed=SEED):
    require(
        ".." not in folder.parts and not os.path.lexists(folder), "unsafe destination"
    )
    parent = folder.parent.resolve(strict=True)
    require(parent == folder.parent.absolute(), "indirect parent")
    files = package(generate(seed), seed)
    with tempfile.TemporaryDirectory(dir=parent, prefix=".c2-") as tmp:
        stage = Path(tmp) / "run"
        stage.mkdir(mode=0o700)
        for name, obj in files.items():
            path = stage / name
            path.write_bytes(canonical(obj))
            path.chmod(0o400)
        manifest = verify(stage, seed)
        require(not os.path.lexists(folder), "destination exists")
        stage.rename(folder)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    op = parser.add_mutually_exclusive_group(required=True)
    op.add_argument("--reference", action="store_true")
    op.add_argument("--output", type=Path)
    op.add_argument("--verify", type=Path)
    op.add_argument("--schema", choices=sorted(FIELDS))
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()
    if args.reference:
        print(canonical(expectations(load(APPROVED))).decode())
        return
    if args.schema:
        print(canonical(schema(args.schema)).decode())
        return
    try:
        manifest = (
            publish(args.output, args.seed)
            if args.output
            else verify(args.verify, args.seed)
        )
    except (OSError, ValueError, ValidationError, AttributeError, RecursionError):
        parser.error("invalid C2 snapshot, policy or destination")
    print(canonical(manifest["counts"]).decode())
    print("manifest SHA-256", hashlib.sha256(canonical(manifest)).hexdigest())


if __name__ == "__main__":
    main()

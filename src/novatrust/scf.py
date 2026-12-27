"""Local-only SCF 2026.4 staging. No source download, extraction or public export."""

import argparse
import hashlib
import json
import os
import sys
import tempfile
import time
from pathlib import Path

from .scf_native import RELEASE, Rejected, decode, fields, require, stage
from .scf_workbook import read_workbook, reconcile

VERSION = "003B2-1.0"
PIN = "e7a88358eb13bd7cc0227392c9f9fc0c9dd17e3a74f8d2bcf3a21413a79fe16f"
MEMBER = "SCF 2026-4 - English (en-US)/JSON/scf-full-2026.4.json"
JSON_BYTES = 60000000
XLSX_BYTES = 12000000
CONFIG_BYTES = 262144
OUTPUT_BYTES = 512_000_000
EXPECTED = {
    "ids": 1606,
    "descriptions": 1606,
    "titles": 1604,
    "sheets": 12,
    "mapping_columns": 14,
}


def read(path, limit):
    require(path.is_file() and not path.is_symlink(), "regular_file_required")
    with path.open("rb") as stream:
        raw = stream.read(limit + 1)
    require(len(raw) <= limit, "byte_limit")
    return raw


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def verify(raw, entry):
    fields(entry, "bytes", "sha256")
    require(
        type(entry["bytes"]) is int
        and entry["bytes"] == len(raw)
        and entry["sha256"] == digest(raw),
        "source_identity",
    )


def verify_archive(path, entry):
    require(
        path
        and path.is_file()
        and not path.is_symlink()
        and path.stat().st_size == entry["bytes"],
        "archive_required",
    )
    with path.open("rb") as stream:
        require(
            hashlib.file_digest(stream, "sha256").hexdigest() == entry["sha256"],
            "archive_identity",
        )


def outside_checkout(directory):
    parent = directory.resolve(strict=True)
    require(
        not any(
            (p / ".git").is_file() or (p / ".git/HEAD").is_file()
            for p in (parent, *parent.parents)
        ),
        "checkout_path",
    )


def inputs(args):
    raw = read(args.manifest, CONFIG_BYTES)
    if not args.synthetic:
        require(
            args.authorized_local and digest(raw) == PIN, "authorization_or_manifest"
        )
    manifest = decode(raw)
    fields(manifest, "id", "release", "counts")
    require(manifest["release"] == RELEASE, "manifest_release")
    if args.synthetic:
        require(
            manifest["id"] == "SYNTHETIC-003B2"
            and not args.archive
            and not args.authorized_local,
            "fixture_identity",
        )
        native, book = manifest["json"], manifest["xlsx"]
    else:
        require(manifest["id"] == "NVT-003B-SMF-001", "manifest_identity")
        for path in (args.json, args.xlsx, args.manifest, args.archive, args.profile):
            if path:
                outside_checkout(path.parent)
        book, archive = manifest["files"]
        verify_archive(args.archive, archive)
        native = next(m for m in manifest["members"] if m["name"] == MEMBER)
    source = read(args.json, JSON_BYTES)
    workbook = read(args.xlsx, XLSX_BYTES)
    verify(source, native)
    verify(workbook, book)
    hashes = {"manifest": digest(raw), "json": digest(source), "xlsx": digest(workbook)}
    if not args.synthetic:
        hashes["archive"] = archive["sha256"]
    data = decode(source)
    if args.synthetic:
        fields(data, "metadata")
        fields(data["metadata"], "fixture")
        require(
            data["metadata"]["fixture"] == "Original NovaTrust exercise",
            "fixture_marker",
        )
    return manifest, hashes, data, read_workbook(workbook)


def publish(output, files):
    # Caller provides a private, trusted parent. No writes into source checkouts.
    parent = output.parent.resolve(strict=True)
    require(
        output.name not in ("", ".", "..") and not os.path.lexists(output),
        "output_exists",
    )
    require(
        not parent.stat().st_mode & 0o077 and parent.stat().st_uid == os.getuid(),
        "private_parent_required",
    )
    outside_checkout(parent)
    remaining = OUTPUT_BYTES
    with tempfile.TemporaryDirectory(dir=parent, prefix=".pending-") as tmp:
        pending = Path(tmp) / "run"
        pending.mkdir(mode=0o700)
        for name, content in files.items():
            with (pending / name).open("x", encoding="utf-8") as stream:
                os.fchmod(stream.fileno(), 0o600)
                # ensure_ascii makes encoded byte count equal to character count.
                encoder = json.JSONEncoder(sort_keys=True, allow_nan=False)
                remaining -= 1
                for chunk in encoder.iterencode(content):
                    remaining -= len(chunk)
                    require(remaining >= 0, "output_limit")
                    stream.write(chunk)
                stream.write("\n")
        require(not os.path.lexists(output), "output_exists")
        pending.rename(output)


def run(args):
    start = time.monotonic()
    manifest, hashes, data, book = inputs(args)
    gate = "synthetic" if args.synthetic else "local_pending_review"
    audit = {
        "gate": gate,
        "adapter": VERSION,
        "sha256": hashes,
        "rights": "restricted_local",
        "manifest": manifest["id"],
        "release": RELEASE,
        "code_revision": args.revision,
        "operation": "inventory" if args.inventory else "inspect",
        "command": "python -m novatrust.scf "
        + (
            "--synthetic"
            if args.synthetic
            else "--authorized-local --archive ARCHIVE --revision SHA"
        )
        + " --json JSON --xlsx XLSX --manifest MANIFEST --output NEW "
        + ("--inventory" if args.inventory else "--profile PROFILE"),
    }
    if not args.synthetic:
        require(
            args.revision
            and len(args.revision) == 40
            and all(c in "0123456789abcdef" for c in args.revision),
            "revision_required",
        )
    files = {}
    if args.inventory:
        status = "inventory_only"
        unresolved = {"absent": 0, "empty": 0}
        for rows in book[1].values():
            for row in rows.values():
                for cell in row.values():
                    if isinstance(cell, dict) and "formula_cache" in cell:
                        unresolved[cell["formula_cache"]] += 1
        files["inventory.json"] = {
            "rights": "restricted_local",
            "unresolved_formula_caches": unresolved,
            "metadata": data.get("metadata"),
            "sheets": book[0],
            "preview": {k: dict(list(v.items())[:100]) for k, v in book[1].items()},
        }
    else:
        raw = read(args.profile, CONFIG_BYTES)
        hashes["profile"] = digest(raw)
        profile = decode(raw)
        fields(profile, "release_field")
        require(isinstance(profile["release_field"], str), "release_field")
        store, counts, tables, populations = stage(data, profile["release_field"])
        report = reconcile(book, profile, tables, populations)
        targets = manifest["workbook"] if args.synthetic else EXPECTED
        expected = manifest["counts"]
        require(
            isinstance(expected, dict)
            and isinstance(targets, dict)
            and targets.keys() == EXPECTED.keys(),
            "expectations",
        )
        require(
            all(
                type(v) is int and v >= 0
                for v in [*targets.values(), *expected.values()]
            ),
            "expectations",
        )
        require(counts.keys() <= expected.keys(), "expected_counts")
        audit.update(
            counts=counts,
            expected_counts={k: expected[k] for k in counts},
            expected_workbook=targets,
            observed_workbook=report["metrics"],
        )
        categories = sorted({d["category"] for d in report["discrepancies"]})
        if counts != audit["expected_counts"]:
            categories.append("count_mismatch")
        if targets != report["metrics"]:
            categories.append("workbook_metrics")
        audit["diagnostics"] = categories
        mismatch = (
            counts != audit["expected_counts"]
            or targets != report["metrics"]
            or any(category != "title" for category in categories)
        )
        status = "blocked" if mismatch else "reconciled"
        files["reconciliation.json"] = report
        if not mismatch:
            files["references.json"] = store
    audit.update(status=status, elapsed_seconds=round(time.monotonic() - start, 3))
    files["run.json"] = audit
    publish(args.output, files)
    return {"adapter": VERSION, "gate": gate, "status": status}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, '{"status":"rejected","error":"arguments"}\n')


def main():
    parser = Parser(description=__doc__, allow_abbrev=False)
    for name in ("manifest", "json", "xlsx", "output"):
        parser.add_argument("--" + name, type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--synthetic", action="store_true")
    mode.add_argument("--authorized-local", action="store_true")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--inventory", action="store_true")
    action.add_argument("--profile", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--revision")
    args = parser.parse_args()
    try:
        summary = run(args)
    except Exception as error:  # noqa: BLE001 - redact third-party parser messages
        # Untrusted parser exceptions can contain restricted literals and paths.
        code = str(error) if isinstance(error, Rejected) else "invalid_input_or_io"
        print(json.dumps({"status": "rejected", "error": code}), file=sys.stderr)
        return 2
    print(json.dumps(summary, sort_keys=True))
    return 3 if summary["status"] == "blocked" else 0


if __name__ == "__main__":
    raise SystemExit(main())

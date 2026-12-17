# NVT-25 · Verify adapter 003B2-1.0

[Architecture, dependency and security limits](../architecture/scf-staging.md) · [Automated tests](../../tests/test_scf.py)

Use an approved POSIX engineering environment with Python 3.12+, the existing
[project dependencies](../../requirements-ci.txt) and a private, nonsynced
working directory outside any checkout. No Excel installation, workbook
package, provider service or additional dependency is required.

## G1 · Synthetic public checks

From the checkout root, follow the [installation steps](../../README.md).
The following creates an original eight-sheet workbook from [fixture code](../../tests/scf_fixture.py).
The fixture hashes are fixed in the [synthetic manifest](../../tests/fixtures/scf/manifest.json).

```sh
python -m pip check
python -m unittest discover -s tests -v
D=$(mktemp -d)
python tests/scf_fixture.py "$D/demo"
python -m novatrust.scf --synthetic \
  --json tests/fixtures/scf/native.json --xlsx "$D/demo/mini.xlsx" \
  --manifest "$D/demo/manifest.json" --profile tests/fixtures/scf/signatures.json \
  --output "$D/demo/run"
```

Expect `gate=synthetic` and `status=reconciled`. Two controls, one domain,
one source, one objective and one request yield two mapping objects, one
linked object, two occurrences of the same linked ID and one unlinked
annotation. One title differs at C5 **in this miniature workbook only**.
Both descriptions agree. The single selected source covers one control.
The sample supplies no evidence about actual release compatibility.

## G2 · Maintainer-only local verification, pending

Richard must confirm the license permits this use and complete independent
code review first. Use an authorized isolated local engineering environment,
outside Codex cloud and public CI. Do not upload any real files, local
profiles, captured terminal sessions, diagnostic details or generated stores.
The authorization flag records operator intent. It cannot establish rights.

### 1. Pin the reviewed revision

Use a clean approved checkout at the independently reviewed PR head.
Set `REVIEWED_SHA` to that full 40-character SHA from the review record
and `PRIVATE` to the absolute path of a new, private directory containing
the unchanged handoff source manifest, original ZIP and standalone workbook.
Use the basenames below. Keep all files confined to this directory.

```sh
set -eu
umask 077
: "${REVIEWED_SHA:?Set the reviewed PR commit}"
: "${PRIVATE:?Set the private working directory}"
test "$(git rev-parse HEAD)" = "$REVIEWED_SHA"
test -z "$(git status --porcelain)"
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m pip check
python -m unittest discover -s tests -v
export PRIVATE
```

### 2. Verify the original bytes and select the exact member

Run locally only. This bounded preparation step checks the reviewed manifest
pin, original archive and standalone workbook before selecting the unique
named JSON member. It creates a fresh fixed-name file without extracting
archive paths. Stop on any failure. Do not substitute the bundled workbook
for the standalone file or change manifest values.

```sh
python - <<'PY'
import os, stat, zipfile
from pathlib import Path
from novatrust.scf import (CONFIG_BYTES, JSON_BYTES, MEMBER, PIN, XLSX_BYTES,
    decode, digest, outside_checkout, read, require, verify, verify_archive)
root = Path(os.environ["PRIVATE"]).resolve(strict=True)
outside_checkout(root)
require(root.stat().st_uid == os.getuid() and root.stat().st_mode & 0o077 == 0, "private_parent")
raw = read(root / "NVT-003B-SMF-001.json", CONFIG_BYTES)
require(digest(raw) == PIN, "manifest_identity")
manifest = decode(raw)
book, archive = manifest["files"]
verify_archive(root / archive["name"], archive)
verify(read(root / book["name"], XLSX_BYTES), book)
entry = next(item for item in manifest["members"] if item["name"] == MEMBER)
with zipfile.ZipFile(root / archive["name"]) as bundle:
    member, = [item for item in bundle.infolist() if item.orig_filename == MEMBER]
    require(member.file_size == entry["bytes"] <= JSON_BYTES, "member_size")
    require(not member.flag_bits & 1 and not stat.S_ISLNK(member.external_attr >> 16), "unsafe_member")
    with bundle.open(member) as stream:
        native = stream.read(JSON_BYTES + 1)
verify(native, entry)
with (root / "native.json").open("xb") as target:
    target.write(native)
PY
```

### 3. Discover and review signatures locally

The manifest specifies 14 candidate source columns but does not identify their
labels, positions or source IDs. It also omits the exact release metadata key.
Run inventory first. It verifies input identities and reads workbook structure.
Inventory is never an import or a successful validation of the native contract.

```sh
inspect_local_scf() {
  python -m novatrust.scf --authorized-local --revision "$REVIEWED_SHA" \
    --manifest "$PRIVATE/NVT-003B-SMF-001.json" \
    --archive "$PRIVATE/SCF 2026-4 - English (en-US).zip" \
    --json "$PRIVATE/native.json" \
    --xlsx "$PRIVATE/secure-controls-framework-scf-2026-4.xlsx" "$@"
}
inspect_local_scf --inventory --output "$PRIVATE/inventory-01"
```

Review `inventory-01/inventory.json` locally. It contains metadata, sheet
names and up to the first 100 stored rows per selected sheet keyed by row
number and column letters. Use a local text editor to create
`$PRIVATE/signatures.json` following the **shape only** of the
[synthetic signature profile](../../tests/fixtures/scf/signatures.json).

- Set release to 2026.4 as a string and release_field to the confirmed
  direct metadata key containing that exact value.
- For each of the seven named sheets supply exact labels in one header row.
  Specify id for each indexed sheet, plus title and description on the main
  sheet. For changes and errata select distinguishing header labels.
- For mappings use the 14 independently confirmed source identifiers as keys
  and exact main-sheet column labels as values. Verify correspondence using
  the focal sheet and native source registry. The manifest provides a count
  only. Never infer a link from a similar title.
- Supply all seven annotation labels following the sample role names. If any
  correspondence, signature or input shape cannot be established, stop and
  record G2 as blocked. Do not substitute fixture coordinates or relax checks.

### 4. Reconcile and retain evidence

In the same shell run the following with a fresh destination.

```sh
inspect_local_scf --profile "$PRIVATE/signatures.json" --output "$PRIVATE/review-01"
```

Exit | Meaning | Local evidence
---|---|---
0 | Inventory only or reconciled, according to status | run.json plus inventory.json, or reconciliation.json and references.json
2 | Fatal rejection, unsupported structure, authorization, hash, parser or I/O failure | Fixed diagnostic on stderr. No new successful store
3 | Unexpected counts or workbook discrepancies | run.json and reconciliation.json only. No reference store

The adapter prints only status, adapter version and gate on successful
publication. Local G2 runs always carry `local_pending_review`. Record the
exit code even on failure. Preserve the private run record with operator-supplied
code revision, redacted command, digests including profile, pre-publication
elapsed time, observed and expected counts and diagnostic categories.
Measure total duration and peak memory locally if available. Fatal errors
may require local inspection of the selected input and environment. Never
send exception dumps or raw differences to cloud services.

### 5. Independent evidence review

The following are **handoff expectations**, pending observation on actual files.

- 1,606 controls, 34 domains, 275 sources, 6,539 objectives and 430 requests.
- 52,869 raw control mappings, 35,183 linked objects, 81,216 linked reference
  occurrences and 17,686 unlinked objects.
- Twelve sheets, 1,606 matching IDs and descriptions, 1,604 matching titles,
  exactly two title discrepancies for private inspection, and matching
  membership for the 14 candidate columns. Confirm the identities of the two
  differences manually. A matching count alone cannot establish them.
- Inspect unresolved change and errata annotations and all recorded header
  coordinates. The earlier failure to locate CT DPA does not prove absence.
  Bundled workbook parity and PDF counts are prior handoff observations
  outside this adapter's checks.

Only independently approved aggregate evidence may be shared after a rights
and confidentiality review. No automatic export exists. A mismatch or
unresolved source identity, profile or license keeps G2 blocked. NVT-25
requires both gates, independent review and maintainer acceptance. SG03
and population-scale catalog decisions remain outstanding.

# NVT-25 · SCF 2026.4 native staging

[Runbook and verification gates](../engineering/scf-verification.md) · [B1 contract boundary](control-contracts.md) · [AMD-03](../decisions/BIP-AMD-03-enterprise-simulation-and-assurance-at-scale.md)

![Synthetic and authorized local lanes use separate manifests before native staging](../assets/diagrams/scf-staging.svg)

[Editable source](../assets/diagrams/scf-staging.dot). Every fatal validation
error stops publication. Both lanes run locally with no network calls. The
distribution ZIP is hashed as an opaque file. The adapter opens only the
separately supplied JSON and standalone XLSX. It never extracts archive members.

## Contract and provenance

[Entry point](../../src/novatrust/scf.py) · [Native validation](../../src/novatrust/scf_native.py) · [Workbook reconciliation](../../src/novatrust/scf_workbook.py)

Contract 003B2-1.0 validates the release-specific projection documented in
the handoff. Source metadata beyond the projection is preserved verbatim as
decoded JSON values. The source hash identifies original bytes. This is not
validation against a complete publisher schema. Real field names and types
remain subject to G2. The metadata field selected by the reviewed profile must
equal the string `2026.4` and `metadata.schema_version` must be `2.0.0`.

Collection | Identity | Required relationships and behavior
---|---|---
domains | identifier | Unique nonblank strings
authoritative_sources | focal_document_identifier | Preserve nullable focal_document_title
controls | scf_id | Resolve scf_domain_identifier, erl_references and non-null mapping sources. Preserve name, description, question, maturity, risk and threat fields
evidence_request_list | erl_id | Resolve each scf_control_ids entry. Require null artifact and description in this projection
assessment_objectives | ao_id | Resolve parent scf_id. Preserve null procedure, expected_result, rigor and parameter. Keep mapping entries as unverified annotations
compensating_controls | Empty array for this release | No inference about workbook compensating measures

Both directions of the control/request references are checked for existence.
The adapter makes no assumption of symmetric membership. The five indexed
collections are nonempty arrays. Each index maps exact native keys to JSON
Pointers within the native document. Source strings retain punctuation,
whitespace and leading zeros. A control mapping with a null source identifier
goes to quarantine with unknown rights. The adapter rejects missing required
fields and unresolved non-null identifiers. Objective annotations cannot
supply control links, even when the framework label matches.

Each linked ID occurrence retains its zero-based ordinal, native pointer,
control ID and tuple of release, source identifier and native string. Repeats
remain distinct. Counts separate raw mapping objects, linked objects, unlinked
objects and linked ID occurrences. Workbook mapping populations instead count
controls with at least one linked ID per selected source. An exact source
column is populated when its scalar value is nonempty and error-free.
Membership does not establish exact requirement-reference equality. Compare membership
per control as well as the two totals. No splitting, fuzzy matching, inferred
equivalence, satisfaction, applicability or assessment result is permitted.

## Workbook boundary

The reader uses Python zipfile and ElementTree with UTF-8 XML, explicit
workbook relationships and standard spreadsheet namespaces. It rejects
duplicate or unsafe member paths, symlinks, encryption, unsupported compression,
DTD/entity declarations and invalid coordinates. It never follows external
targets or runs formulas, macros or embedded objects. It reads shared, inline
and cached scalar values without applying number formats or evaluating links.
Inventory counts absent and empty formula caches separately across selected
sheets. The preview marks unresolved cells with a `formula_cache` field.
Neither state can supply a header or an indexed ID, title, description or
selected mapping. Required unresolved cells block publication of references.
Annotation markers stay unresolved. Unselected columns supply no evidence.
OOXML errors retain an `error` key in
inventory and unresolved annotations. Errors cannot match header labels.
An error in an indexed ID, control title, description or selected mapping
cell stops reconciliation before publication, even in a cached formula. No attempt is made to prove cache freshness.

The release-specific profile supplies exact header strings. Ordinary roles
are exactly `id`, `title`, `description` on the main sheet, `id` on other
indexed sheets and `entry` on changes and errata. The adapter checks these
sets before adding the seven fixed annotation roles and generating one
`map:<source>` role per selected registered source. Each role must have a
distinct label and column on its sheet. A single row per
sheet must contain all selected labels exactly once. The reader records row,
column and cell coordinates. It compares identifiers across five sheets, then
checks control titles, descriptions and mapping membership. Legacy,
compensating, applicability and risk fields retain typed local coordinates.
Change and errata rows remain unresolved local annotations. Other sheet names
are inventoried only. Multiple header tiers, aliases, merged cells without
values or differing cached representations may require a reviewed revision.
A profile establishes an operator-selected correspondence, never publisher
approval. No real header coordinates were supplied with the handoff.

## Bounds and publication

Boundary | Limits per run
---|---
Files | JSON 60,000,000 bytes, XLSX 12,000,000, profile and manifest 262,144 each. G2 ZIP size and digest pinned by manifest
JSON | 32 nesting levels, 2,500,000 structural tokens, 131,072 characters per string, 20,000 items per list or object, 20,000 total indexed records
References | 4,096 per relationship list and linked occurrences per control, 300,000 each for raw control mappings, annotations and linked occurrences
XLSX | 512 parts, 192 MB declared expansion, 250× per part, 2 MB each for workbook and relationship XML, 48 levels in streamed sheets and shared strings, 2 million cells and shared strings each, 128 million decoded cell characters
Reports | 128 signature labels per sheet, 50,000 discrepancies, 512 MB combined serialized output

These B2 limits exceed the documented source sizes and observed indexed
populations. They bound inputs and selected work, without promising a process
memory ceiling. Use a resource-limited local process. Actual peak memory,
fan-out and workbook expansion require measurement. The miniature B1 limits
remain unchanged. B1 reviewer authorization and bounded catalog capacity
remain separate downstream requirements.

Use a private, trusted POSIX parent owned by the operator with no group or
other access and no concurrent writers. Output under a Git checkout is
rejected. A new directory is staged on the same filesystem and renamed only
after complete writes. Existing paths are refused. Files have mode 0600 and
the directory 0700. This prevents accidental replacement through this tool.
The owner can still modify files. It provides no WORM storage, encryption,
ACL audit or crash-durability guarantee.

All files inherit restricted local handling including the synthetic store.
Unknown annotations stay unknown. No B1 conversion, public record or
aggregate export, downstream control selection or execution exists. Keep
each release isolated and retain prior runs. Rename, split, merge and
retirement correspondences need separate reviewed decisions before reuse.
Native identifiers never determine stable B1 objective identities.

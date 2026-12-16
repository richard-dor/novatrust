# 003B1 · Common control information contracts

NVT-24 implements the source-independent part of [AMD-03](../decisions/BIP-AMD-03-enterprise-simulation-and-assurance-at-scale.md)
using the [S1 blueprint](enterprise-blueprint.md). The [original synthetic example](../../src/novatrust/data/control-contracts.v1.json)
contains two fictional source editions and two native references. One objective
requires another person to review evidence releases. The archive and review
queues implement that objective separately. Each has its own applicability
record, illustrative reviewed mapping and manual procedure.

![One of the two branches from objective to procedure](../assets/diagrams/control-contracts.svg)

[Editable diagram](../assets/diagrams/control-contracts.dot). The diagram follows
SYS004. SYS012 uses the same objective revision with a different requirement
and an intersects relationship. Neither path reports a performed test.

## Run locally

Follow the [installation instructions](../../README.md) with Python 3.12+.
The existing jsonschema dependency validates the closed
[Draft 2020-12 schema](../../src/novatrust/control_schema.py). The
[semantic validator](../../src/novatrust/control_catalog.py) resolves references
and enforces policy. No new dependencies, credentials or network access are needed.

```sh
python -m novatrust.control_catalog --schema
python -m novatrust.control_catalog
python -m novatrust.control_catalog --input src/novatrust/data/control-contracts.v1.json --export-summary
```

The default input is the installed example. Add `--previous PATH` to validate
a successor against a trusted earlier catalog. Validation emits deterministic
JSON to stdout with status and contract version. Explicit summary export adds
allowlisted counts only. Exit 0 indicates a valid contract or schema display.
Exit 2 indicates invalid input, unreadable files or denied export. Validation
diagnostics use fixed error types and structural paths on stderr. No report
file is created. Reinstall after editing packaged files.

To reproduce a negative case without altering the fixture, run from the
checkout root in the installed environment.

```sh
python - <<'PY'
from novatrust.control_catalog import Invalid, SAMPLE, read_catalog, validate_catalog
data = read_catalog(SAMPLE)
data["mappings"][0]["reviewer"] = None
try:
    validate_catalog(data)
except Invalid as error:
    print(error)
PY
```

Expected diagnostic is `$.mappings[0]: review_metadata`. Python callers use
`validate_catalog(data, previous=None, export=False)`. Use `read_catalog(Path(...))`
at the file boundary to retain duplicate-key and input-size checks.

## Identity, history and joins

Catalog 1.0 binds S1 blueprint 1.2. Every record has an opaque ID, positive
integer revision, lifecycle (draft, active or retired), origin, rights and
provenance. An ID belongs to one registry. Revisions begin at one without gaps.
Append a revision to change content. Retirement ends the chain. Active records
must reference revisions recorded as active. An exact historical reference
such as OBJ1@1 stays pinned when OBJ1@2 appears. The validator never selects
a latest revision or silently migrates a reference. Use a new ID for a new
objective and review splits, merges and retirements explicitly. Compare with
a trusted prior file to detect omission or rewriting of existing revisions.
A standalone snapshot cannot establish historical immutability.

Registry | Required relationship and decision rule
---|---
Source editions | Publisher, title and edition identify an edition. Record retrieval date and HTTPS locator. Acquired material requires a SHA-256 declaration. No fetch or authenticity verification occurs.
Requirements | Pin one source revision. Retain the native string exactly, including leading zeros and punctuation, locator and allowed scopes. A second ID cannot claim the same native reference in that source revision.
Applicability | Pin a requirement, one scope, basis, facts, rationale, active reviewer, effective date and review trigger. The source follows from the requirement. Do not infer applicability from a reference.
Objectives | Pin an original statement or a reference with declared external authorization. Keep domain, accountable owner, scope, rationale and assessment mode independent of any source identifier.
Mappings | Pin the focal objective and target requirement. Preserve rationale, limits, provenance and any upstream value separately. Review needs a reviewer and UTC timestamp.
Implementations | Bind one objective, mapping and applicability revision at one scope. Include an owner, named parameters, effective interval, dependencies and optional same-objective inheritance. Dependency and inheritance edges together must be acyclic.
Procedures | Bind one implementation and exact subject, positive freshness in hours and an evidence contract. Manual procedures require steps, automated ones a registered code, hybrid both. Mode must match the objective.

Owners and reviewers must be active S1 anchors. Scopes are S1 systems or
business services. S1 does not yet supply a generated asset inventory.
Calendar dates use YYYY-MM-DD. Review timestamps use UTC whole seconds with
a trailing Z. Effective dates cannot predate their supporting decisions.
The registry recognizes STORAGE_PRIVATE_V1 only for the existing private
storage check's subject. Code identifiers and human steps are data. Input
cannot select a Python import or execute an expression.

### Applicability and relationship semantics

An active implementation requires applicable (internal or legal basis),
contractual (contract basis) or adopted (adopted basis). Legal and contract
bases require law and contract sources respectively. Fictional sources cannot
establish either. Conditional, not_applicable and undetermined decisions
still need documented facts and review. They cannot support an active
implementation. The validator checks consistency of declarations. It cannot
verify legal opinions, reviewers' authority or the truth of supplied facts.

Direction is always focal_to_target. Equal, subset, superset and intersects
describe the focal objective's stated coverage relative to the target.
Supports indicates a contribution without equivalence. No_relationship
records a negative review. Unspecified is reserved for external candidates
with a preserved upstream value. Candidates have no review metadata.
An active implementation needs a reviewed positive link matching both its
objective and its applicability requirement. There is no inversion, transitive
closure, compliance conclusion or satisfaction inference. Counts distinguish
record revisions from distinct objective IDs. Reviewed mapping counts include
historical reviewed revisions and carry no coverage or effectiveness claim.

## Rights and trust boundary

Use only independently authored synthetic files in this workspace and CI.
The reader accepts at most 2,000,000 bytes, 1,000 total records, 20 levels of
JSON nesting and 128 items per nested list. These are miniature B1 limits.
Duplicate keys, floating-point numbers, nonstandard numeric constants and
unknown fields are invalid. Keep any separately authorized local material
outside the repository. No record export is provided.

Every record must declare original_public, restricted_local or unknown.
Missing classifications fail validation. Unknown is restricted. The entire
catalog, including historical records, inherits the most restrictive input.
Summary export requires all records to be original and original_public,
all editions fictional and no local text or upstream values. A single
restricted record blocks the summary even when its consumers claim public
rights. Declarations cannot grant copyright clearance. The CLI cannot police
out-of-band copies, prove authorship or authenticate a claimed permission.

## Downstream design interfaces only

Future records retain the same identity, origin, rights, provenance and
revision rules. They are excluded from the B1 input schema.

Record | Minimum future contract
---|---
Evidence | Source revision and snapshot, subject, observation and collection times, method, typed value, classification and integrity digest when available
Result | Run ID, exact procedure and implementation revisions, subject, evidence references, evaluation time, execution, applicability and review statuses, optional outcome and explanation
Finding | Result references, scope, service and risk references, owner, severity with rationale, state and remediation
Human decision | Finding and result references, actor, delegation, rationale, disposition, expiry or conditions and optional retest reference

Reserve PASS, FAIL and UNKNOWN for deterministic executions. Missing or
stale required evidence cannot support PASS. Keep nonapplicability, unperformed
work, errors and required human review separate from outcome. Never aggregate
to PASS with incomplete required coverage or unresolved mandatory review.
Exceptions and risk decisions retain previous findings. The legacy S0 evaluator
continues to use its own contracts and outcomes.

## Verification and next boundary

Run `python -m unittest discover -s tests -v`. The [B1 tests](../../tests/test_control_catalog.py)
cover schema and identity failures, revision preservation, scoped applicability,
direction, review, dependencies, human and registered procedures, input limits,
deterministic CLI output, diagnostic redaction and mixed rights. The existing
tests check S0 results, Wave 1 samples and S1 reconciliation.

003B2 needs separate authorization after independent acceptance of B1.
It depends on approved local-use terms, manifest and release verification
against authorized bytes, native source contract checks and workbook
reconciliation in the authorized local environment. No upstream distribution,
adapter, control selection or source mapping is included here. SG03 and
release authorization remain open.

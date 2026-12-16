import json
import subprocess
import sys
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from jsonschema import Draft202012Validator

from novatrust.control_catalog import (
    MAX_BYTES,
    SAMPLE,
    Invalid,
    read_catalog,
    validate_catalog,
)
from novatrust.control_schema import CATALOG, RECORDS

STORAGE = Path(__file__).parent / "fixtures/storage-private.v1.json"


def retire(data, *kinds):
    for kind in kinds:
        data[kind].append(dict(data[kind][0], revision=2, lifecycle="retired"))


class ControlContracts(unittest.TestCase):
    def setUp(self):
        self.data = read_catalog(SAMPLE)

    def reject(self, kind, **fields):
        for name, value in fields.items():
            with self.subTest(kind=kind, field=name):
                changed = deepcopy(self.data)
                changed[kind][0][name] = value
                with self.assertRaises(Invalid):
                    validate_catalog(changed)

    def test_schema_and_sample(self):
        Draft202012Validator.check_schema(CATALOG)
        summary = validate_catalog(self.data, export=True)
        self.assertEqual(summary["objective_ids"], 1)
        self.assertEqual(summary["reviewed_mappings"], 2)
        self.assertEqual(
            summary["records"], {k: 1 if k == "objectives" else 2 for k in RECORDS}
        )
        self.assertEqual(
            set(summary),
            {"status", "version", "objective_ids", "reviewed_mappings", "records"},
        )
        self.assertNotIn("PASS", json.dumps(summary))

    def test_closed_contracts(self):
        for kind in RECORDS:
            self.reject(
                kind,
                revision=True,
                rights="licensed",
                provenance=" ",
                outcome="PASS",
                lifecycle="deleted",
            )
        for key, value in (("version", "1.1"), ("synthetic", False), ("results", [])):
            with self.assertRaises(Invalid):
                validate_catalog({**self.data, key: value})

    def test_required_fields(self):
        for kind in RECORDS:
            for field in ("rights", "origin", "provenance", "id", "revision"):
                changed = deepcopy(self.data)
                del changed[kind][0][field]
                with self.assertRaises(Invalid):
                    validate_catalog(changed)

    def test_duplicate_ids(self):
        for kind in RECORDS:
            changed = deepcopy(self.data)
            changed[kind].append(dict(changed[kind][0], provenance="new"))
            with self.assertRaisesRegex(Invalid, "duplicate_identity"):
                validate_catalog(changed)
        self.reject("objectives", id="SRC1")
        self.data["requirements"].append(dict(self.data["requirements"][0], id="REQ3"))
        with self.assertRaisesRegex(Invalid, "duplicate_native"):
            validate_catalog(self.data)

    def test_revision_history(self):
        previous = deepcopy(self.data)
        objective = self.data["objectives"][0]
        self.data["objectives"].append(
            dict(objective, revision=2, statement="Revised exercise.")
        )
        summary = validate_catalog(self.data, previous, export=True)
        self.assertEqual(summary["objective_ids"], 1)
        self.assertEqual(summary["records"]["objectives"], 2)
        self.assertEqual(self.data["mappings"][0]["focal"], "OBJ1@1")
        objective["statement"] = "rewritten history"
        with self.assertRaisesRegex(Invalid, "immutable_revision"):
            validate_catalog(self.data, previous)

    def test_revision_gaps_and_retirement(self):
        self.reject("objectives", revision=3, lifecycle="retired")
        source = self.data["sources"][0]
        self.data["sources"].extend(
            [dict(source, revision=2, lifecycle="retired"), dict(source, revision=3)]
        )
        with self.assertRaisesRegex(Invalid, "invalid_history"):
            validate_catalog(self.data)

    def test_retirement_blocks_current_but_preserves_history(self):
        for kind in set(RECORDS) - {"procedures"}:
            with self.subTest(kind=kind):
                data = read_catalog(STORAGE)
                retire(data, kind)
                data[kind].reverse()
                self.assertEqual(
                    validate_catalog(data, historical=True)["status"], "history_valid"
                )
                with self.assertRaisesRegex(Invalid, "retired_reference"):
                    validate_catalog(data)
                with self.assertRaisesRegex(Invalid, "historical_export_denied"):
                    validate_catalog(data, historical=True, export=True)

    def test_retired_consumers_preserve_exact_history(self):
        data = read_catalog(STORAGE)
        previous = deepcopy(data)
        retire(data, *RECORDS)
        validate_catalog(data, previous)
        self.assertEqual(data["procedures"][0]["implementation"], "IMP_STORAGE@1")
        data["procedures"][0]["implementation"] = "IMP_STORAGE@2"
        with self.assertRaisesRegex(Invalid, "immutable_revision"):
            validate_catalog(data, previous, historical=True)
        with self.assertRaisesRegex(Invalid, "inactive_reference"):
            validate_catalog(data, historical=True)

    def test_new_consumer_cannot_reuse_retired_identity(self):
        data = read_catalog(STORAGE)
        retire(data, "implementations", "procedures")
        previous = deepcopy(data)
        data["procedures"].append(dict(data["procedures"][0], id="PROC_NEW"))
        with self.assertRaisesRegex(Invalid, "retired_reference"):
            validate_catalog(data, previous)
        data["procedures"].append(
            dict(data["procedures"][-1], revision=2, lifecycle="retired")
        )
        with self.assertRaisesRegex(Invalid, "retired_reference"):
            validate_catalog(data, previous)

    def test_draft_does_not_hide_active_consumer(self):
        data = read_catalog(STORAGE)
        retire(data, "implementations")
        data["procedures"].append(
            dict(data["procedures"][0], revision=2, lifecycle="draft")
        )
        with self.assertRaisesRegex(Invalid, "retired_reference"):
            validate_catalog(data)

    def test_transitive_retirement_through_superseded_revision(self):
        data = read_catalog(STORAGE)
        retire(data, "sources")
        data["sources"].append(
            dict(data["sources"][0], id="OTHER", title="Replacement")
        )
        data["requirements"].append(
            dict(data["requirements"][0], revision=2, source="OTHER@1")
        )
        with self.assertRaisesRegex(Invalid, "retired_reference"):
            validate_catalog(data)
        self.assertEqual(data["applicability"][0]["requirement"], "REQ_STORAGE@1")

    def test_historical_cli(self):
        data = read_catalog(STORAGE)
        retire(data, "objectives")
        with TemporaryDirectory() as folder:
            path = Path(folder) / "history.json"
            path.write_text(json.dumps(data))
            command = [
                sys.executable,
                "-m",
                "novatrust.control_catalog",
                "--input",
                path,
            ]
            result = subprocess.run(
                command + ["--historical"], capture_output=True, check=True
            )
            self.assertEqual(json.loads(result.stdout)["status"], "history_valid")
            result = subprocess.run(
                command + ["--export-summary"], capture_output=True, check=False
            )
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            self.assertIn(b"retired_reference", result.stderr)

    def test_null_previous_is_not_an_absent_snapshot(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "prior.json"
            path.write_text("null")
            result = subprocess.run(
                [sys.executable, "-m", "novatrust.control_catalog", "--previous", path],
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn(b"invalid_previous", result.stderr)
            self.assertFalse(result.stdout)

    def test_references(self):
        self.reject("requirements", source="SRC1@2", scope=["SYS999"])
        self.reject(
            "applicability", requirement="REQ1", scope="SYS012", reviewer="P012"
        )
        self.reject("objectives", owner="P999", scope=["BS999"])
        self.reject(
            "implementations",
            owner="P012",
            applicability="APP2@1",
            mapping="MAP2@1",
            objective="OBJ1@8",
            scope="SYS012",
            inherits="IMP3@1",
        )
        self.reject("procedures", implementation="IMP2@1", subject="SYS999")

    def test_duplicate_edition(self):
        self.data["sources"].append(dict(self.data["sources"][0], id="SRC3"))
        with self.assertRaisesRegex(Invalid, "duplicate_edition"):
            validate_catalog(self.data)

    def test_service_scope(self):
        for kind in ("requirements", "objectives"):
            self.data[kind][0]["scope"][0] = "BS007"
        for kind in ("applicability", "implementations"):
            self.data[kind][0]["scope"] = "BS007"
        self.data["procedures"][0]["subject"] = "BS007"
        validate_catalog(self.data)

    def test_acquisition(self):
        self.reject(
            "sources",
            retrieved="2026-02-29",
            acquired=True,
            sha256="a" * 64,
            url="file:///source",
        )
        self.data["sources"][0].update(acquired=True, sha256="a" * 64)
        validate_catalog(self.data)

    def test_applicability_boundaries(self):
        self.reject(
            "applicability",
            state="contractual",
            basis="legal",
            facts=[],
            rationale="",
            review_trigger=" ",
            effective="2026-12-06",
        )
        for state in ("conditional", "not_applicable", "undetermined"):
            self.reject("applicability", state=state)
        self.data["applicability"][0].update(basis="adopted", state="adopted")
        validate_catalog(self.data)

    def test_mapping_semantics(self):
        self.reject(
            "mappings",
            direction="both",
            focal="REQ1@1",
            target="OBJ1@1",
            reviewer=None,
            reviewed_at="2026-02-31T12:00:00Z",
            relation="equivalent",
            review="candidate",
        )
        for relation in ("no_relationship", "unspecified"):
            self.reject("mappings", relation=relation)
        for relation in ("equal", "subset", "superset", "intersects", "supports"):
            self.data["mappings"][0]["relation"] = relation
            self.assertNotIn(
                "PASS", json.dumps(validate_catalog(self.data, export=True))
            )

    def test_candidate_cannot_support_active_implementation(self):
        mapping = self.data["mappings"][0]
        mapping.update(
            origin="external",
            rights="unknown",
            upstream_value="Example 000.1",
            reviewer=None,
            reviewed_at=None,
            review="candidate",
            relation="unspecified",
        )
        with self.assertRaisesRegex(Invalid, "unsupported_mapping"):
            validate_catalog(self.data)
        self.data["implementations"][0]["lifecycle"] = "draft"
        self.data["procedures"][0]["lifecycle"] = "draft"
        validate_catalog(self.data)
        mapping.update(
            review="reviewed", reviewer="P016", reviewed_at="2026-12-04T12:00:00Z"
        )
        with self.assertRaisesRegex(Invalid, "unreviewed_relation"):
            validate_catalog(self.data)

    def test_external_objective(self):
        obj = self.data["objectives"][0]
        obj.update(
            origin="external",
            rights="restricted_local",
            statement=None,
            external_reference="REQ1@1",
        )
        self.data["requirements"][0]["scope"].append("SYS012")
        with self.assertRaisesRegex(Invalid, "external_authorization"):
            validate_catalog(self.data)
        obj["authorization"] = "Fictional local permission"
        validate_catalog(self.data)
        with self.assertRaisesRegex(Invalid, "export_denied"):
            validate_catalog(self.data, export=True)

    def test_dependency_cycles(self):
        self.reject("implementations", expires="2026-12-05", dependencies=["IMP1@1"])
        self.data["implementations"][0]["dependencies"] = ["IMP2@1"]
        validate_catalog(self.data)
        self.data["implementations"][1]["inherits"] = "IMP1@1"
        with self.assertRaisesRegex(Invalid, "dependency_cycle"):
            validate_catalog(self.data)

    def test_procedure_contract(self):
        self.reject(
            "procedures",
            code="RUN",
            steps=[],
            freshness_hours=0,
            mode="automatic",
            evidence_contract="",
        )
        self.data = read_catalog(STORAGE)
        validate_catalog(self.data)
        self.reject("procedures", code="IMPORT_MODULE")

    def test_unrelated_objective_on_same_system(self):
        self.data["procedures"].pop()
        for mode in ("automated", "hybrid"):
            self.data["objectives"][0]["mode"] = mode
            self.data["procedures"][0].update(
                mode=mode,
                code="STORAGE_PRIVATE_V1",
                evidence_contract="EFFECTIVE_PUBLIC_READ_BOOLEAN_V1",
                steps=["Review access"] if mode == "hybrid" else [],
            )
            with self.assertRaisesRegex(Invalid, "procedure_objective"):
                validate_catalog(self.data)

    def test_incompatible_objective_revision(self):
        data = read_catalog(STORAGE)
        data["objectives"].append(dict(data["objectives"][0], revision=2))
        data["mappings"][0]["focal"] = "OBJ_STORAGE@2"
        data["implementations"][0]["objective"] = "OBJ_STORAGE@2"
        with self.assertRaisesRegex(Invalid, "procedure_objective"):
            validate_catalog(data)

    def test_relabelled_objective(self):
        data = read_catalog(STORAGE)
        data["objectives"][0]["statement"] = self.data["objectives"][0]["statement"]
        with self.assertRaisesRegex(Invalid, "procedure_objective"):
            validate_catalog(data)

    def test_unregistered_scope(self):
        data = read_catalog(STORAGE)
        for kind in ("objectives", "requirements"):
            data[kind][0]["scope"] = ["SYS012"]
        for kind in ("implementations", "applicability"):
            data[kind][0]["scope"] = "SYS012"
        data["procedures"][0]["subject"] = "SYS012"
        with self.assertRaisesRegex(Invalid, "procedure_scope"):
            validate_catalog(data)

    def test_incompatible_evidence(self):
        data = read_catalog(STORAGE)
        data["procedures"][0]["evidence_contract"] = "RELEASE_APPROVAL_V1"
        with self.assertRaisesRegex(Invalid, "procedure_evidence"):
            validate_catalog(data)

    def test_mixed_rights(self):
        for kind in RECORDS:
            for rights in ("unknown", "restricted_local"):
                changed = deepcopy(self.data)
                changed[kind][0]["rights"] = rights
                self.assertEqual(set(validate_catalog(changed)), {"status", "version"})
                with self.assertRaisesRegex(Invalid, "export_denied"):
                    validate_catalog(changed, export=True)
        self.reject("requirements", local_text="private example")

    def test_input_limits(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "fixture"
            for raw in [
                b"{",
                b'{"a":0,"a":1}',
                b"1.0",
                b"NaN",
                b"\xff",
                b" " * (MAX_BYTES + 1),
                b"[" * 25 + b"]" * 25,
            ]:
                path.write_bytes(raw)
                with self.assertRaises(Invalid):
                    validate_catalog(read_catalog(path))
        self.data["sources"] = [self.data["sources"][0]] * 1000
        with self.assertRaisesRegex(Invalid, "record_count"):
            validate_catalog(self.data)

    def test_cli_deterministic_and_redacted(self):
        cmd = [sys.executable, "-m", "novatrust.control_catalog", "--export-summary"]
        first = subprocess.run(cmd, capture_output=True, check=True)
        self.assertEqual(
            first.stdout, subprocess.run(cmd, capture_output=True, check=True).stdout
        )
        self.assertEqual(
            json.loads(first.stdout), validate_catalog(self.data, export=True)
        )
        with TemporaryDirectory() as folder:
            path = Path(folder) / "private-marker.json"
            for value in ("unknown", "private-marker"):
                self.data["sources"][0].update(title="private-marker", rights=value)
                path.write_text(json.dumps(self.data))
                result = subprocess.run(
                    cmd + ["--input", path], capture_output=True, check=False
                )
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertNotIn(b"private-marker", result.stderr)
                self.assertIn("$", json.loads(result.stderr)["error"])

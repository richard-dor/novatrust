"""Black-box C2 snapshots and adversarial relationship mutations."""

import tempfile
import unittest
from collections import Counter
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

from jsonschema import Draft202012Validator, ValidationError

from novatrust.contracts import load
from novatrust.identity import CLOCK, FIELDS, SEED, canonical, generate, uid
from novatrust.identity_validation import check, schema
from novatrust.workforce import publish, verify


class Identity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = generate()

    def reject(self, name, field, value, index=0):
        with self.subTest(name=name, field=field):
            rows = deepcopy(self.data)
            rows[name][index][field] = value
            with self.assertRaises((ValueError, ValidationError)):
                check(rows)

    def test_schema(self):
        for name in FIELDS:
            Draft202012Validator.check_schema(schema(name))
        self.reject("hr.people", "extra", None)
        self.reject("graph.users", "accountEnabled", None)

    def test_independent_counts(self):
        counts = check(self.data)
        self.assertEqual(counts["identity.bindings"], 370)
        self.assertEqual(counts["graph.group_members"], 750)
        self.assertEqual(
            Counter(r["employment_status"] for r in self.data["hr.people"]),
            {"active": 250, "departed": 25},
        )
        self.assertEqual(
            len({a["department_id"] for a in self.data["local.teams"]}), 12
        )
        self.assertEqual(len(self.data["local.teams"]), 46)
        self.assertEqual(len(self.data["graph.role_eligibility"]), 10)
        self.assertEqual(len(self.data["graph.role_active"]), 2)

    def test_seed(self):
        other = generate(SEED + 1)
        self.assertEqual(check(other, SEED + 1), check(self.data))
        self.assertNotEqual(self.data["hr.people"], other["hr.people"])

        def anchors(rows):
            return [r for r in rows["hr.people"] if r["person_id"].startswith("P0")]

        self.assertEqual(len(anchors(other)), 16)
        self.assertEqual(anchors(other), anchors(self.data))

    def test_alias(self):
        b = {r["principal_id"]: r for r in self.data["identity.bindings"]}
        self.assertEqual(b["A01"]["person_id"], "P012")
        self.assertEqual(b["A02"]["person_id"], "P005")
        self.assertNotEqual(
            b["A02"]["provider_object_id"], b["USR-P005"]["provider_object_id"]
        )
        ticket = uid("request", ["A02", "Security Administrator"])
        i = next(
            i
            for i, r in enumerate(self.data["itsm.approvals"])
            if r["request_id"] == ticket
        )
        self.reject("itsm.approvals", "approver_person_id", "P005", i)

    def test_nonhuman(self):
        self.reject("graph.owners", "owner_id", "unknown")
        self.reject(
            "graph.service_principals",
            "appId",
            self.data["graph.service_principals"][0]["id"],
        )
        i = next(
            i
            for i, g in enumerate(self.data["app.observed_grants"])
            if g["principal_id"].startswith("AGT")
        )
        self.reject("app.observed_grants", "actions", ["approve_payment"], i)
        self.reject("local.workload", "owner_person_id", "P012")

    def test_roles(self):
        self.reject("graph.role_eligibility", "roleDefinitionId", "UNKNOWN")
        self.reject("graph.role_eligibility", "endDateTime", CLOCK)
        self.reject("graph.role_active", "principalId", uid("object", "A02"))
        self.reject("local.privilege", "scope_id", "")
        self.reject("local.sponsorship", "valid_until", CLOCK)
        self.reject("identity.bindings", "account_class", "unknown")
        self.reject("graph.group_members", "member_id", uid("object", "A02"))
        self.reject(
            "app.observed_grants", "principal_id", self.data["graph.groups"][0]["id"]
        )

    def test_duplicates_missing(self):
        self.reject("graph.users", "id", self.data["graph.users"][1]["id"])
        self.reject("hr.people", "manager_person_id", "absent")
        for name in ("itsm.approvals", "local.eligibility", "graph.role_eligibility"):
            rows = deepcopy(self.data)
            rows[name].pop()
            with self.assertRaises(ValueError):
                check(rows)
        rows = deepcopy(self.data)
        del rows["graph.users"][0]["accountEnabled"]
        with self.assertRaises(ValidationError):
            check(rows)

    def test_disabled_and_pending(self):
        users = {u["id"]: u for u in self.data["graph.users"]}
        self.assertIs(users[uid("object", "A01")]["accountEnabled"], False)
        self.assertIsNone(users[uid("object", "A02")]["employeeId"])
        self.assertFalse(users[uid("object", "SVC01")]["accountEnabled"])
        self.assertFalse(
            any(g["principal_id"] == "SVC01" for g in self.data["app.observed_grants"])
        )

    def test_publication(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            self.assertEqual(publish(a), publish(b))
            self.assertEqual(
                {p.name: p.read_bytes() for p in a.iterdir()},
                {p.name: p.read_bytes() for p in b.iterdir()},
            )
            self.assertFalse((a / "reference.json").exists())
            with self.assertRaises(ValueError):
                publish(a)
            with self.assertRaises(ValueError):
                publish(a / ".." / "c")
            p = a / "hr.people.json"
            original = load(p)
            p.chmod(0o600)
            for field, value in [
                ("coverage", "partial"),
                ("tenant_id", "foreign"),
                ("synthetic", False),
                ("record_count", 0),
            ]:
                p.write_bytes(canonical({**original, field: value}))
                with self.assertRaises(ValueError):
                    verify(a)
            p.unlink()
            with self.assertRaises(ValueError):
                verify(a)

    def test_atomic_failure(self):
        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(Path, "write_bytes", side_effect=OSError),
        ):
            with self.assertRaises(OSError):
                publish(Path(tmp) / "run")
            self.assertFalse(list(Path(tmp).iterdir()))

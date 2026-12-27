"""Review regressions exercise semantic checks without exact replay."""

import unittest
from collections import Counter
from copy import deepcopy
from unittest.mock import patch

from jsonschema import ValidationError

from novatrust.identity import CLOCK, canonical, generate, uid
from novatrust.identity_validation import reconcile


class Reconciliation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = generate()

    def setUp(self):
        replay = patch(
            "novatrust.identity_validation.generate", side_effect=AssertionError
        )
        replay.start()
        self.addCleanup(replay.stop)

    def reject(self, *edits):
        rows = deepcopy(self.snapshot)
        for dataset, selector, changes in edits:
            record = (
                next(
                    r
                    for r in rows[dataset]
                    if all(r[k] == v for k, v in selector.items())
                )
                if selector
                else rows[dataset][0]
            )
            record.update(changes)
            rows[dataset].sort(key=canonical)
        with self.assertRaises((ValueError, ValidationError)):
            reconcile(rows)

    def test_direct_positive(self):
        self.assertEqual(reconcile(self.snapshot)["local.scopes"], 1088)
        self.assertEqual(reconcile(generate(42))["local.agents"], 10)

    def test_native_roles(self):
        helpdesk = {"principalId": uid("object", "ADM05")}
        self.reject(("graph.role_eligibility", helpdesk, {"directoryScopeId": "/"}))
        self.reject(
            (
                "graph.role_eligibility",
                helpdesk,
                {"principalId": uid("object", "APP01")},
            )
        )
        self.reject(
            (
                "graph.role_active",
                {},
                {
                    "roleDefinitionId": self.snapshot["graph.role_eligibility"][0][
                        "roleDefinitionId"
                    ]
                },
            )
        )
        self.reject(("graph.role_active", {}, {"endDateTime": "2027-01-01T00:00:00Z"}))

    def test_au(self):
        for person in ("USR-P005", "A02", "A01"):
            self.reject(("local.au", {}, {"user_id": uid("object", person)}))
        self.reject(("local.au", {}, {"scope_id": "/"}))

    def test_chronology_and_ownership(self):
        self.reject(
            ("hr.people", {"employment_status": "departed"}, {"hired_at": CLOCK})
        )
        self.reject(
            (
                "hr.people",
                {"employment_status": "active"},
                {"hired_at": "2027-01-01T00:00:00Z"},
            )
        )
        self.reject(("graph.owners", {}, {"owner_id": "missing"}))
        self.reject(("graph.owners", {}, {"owner_id": uid("object", "A01")}))
        self.reject(("local.eligibility", {}, {"valid_until": CLOCK}))
        self.reject(("local.eligibility", {}, {"valid_from": "yesterday"}))

    def test_provider_ids(self):
        users = self.snapshot["graph.users"]
        codes = [u["employeeId"] for u in users if u["employeeId"] is not None]
        self.assertEqual(Counter(map(len, codes)), {16: 275})
        self.assertEqual(len(set(codes)), 275)
        self.assertEqual(len(users) - len(codes), 65)
        for value in ("X" * 17, codes[1], None):
            self.reject(
                ("graph.users", {"employeeId": codes[0]}, {"employeeId": value})
            )
        self.reject(
            ("identity.bindings", {"principal_id": "A01"}, {"person_id": "P005"})
        )
        with (
            patch("novatrust.identity.employee_code", return_value="SAME"),
            self.assertRaisesRegex(ValueError, "collision"),
        ):
            generate()

    def test_widened_scope(self):
        for field, value in (
            ("boundary", "all"),
            ("owner_person_id", "P012"),
            ("system_id", "UNKNOWN"),
            ("actions", ["write_all"]),
        ):
            self.reject(("local.scopes", {}, {field: value}))
        self.reject(
            (
                "local.scopes",
                {"scope_type": "collaboration_space"},
                {"scope_type": "tenant_inventory"},
            )
        )
        self.reject(("policy.authorization", {}, {"scope": "all"}))

    def test_consistent_scope_substitution(self):
        grant = next(
            g
            for g in self.snapshot["app.observed_grants"]
            if g["principal_id"].startswith("USR-")
        )
        self.reject(
            *[
                (name, {"scope_id": grant["scope_id"]}, {"scope_id": "foreign"})
                for name in (
                    "local.scopes",
                    "local.eligibility",
                    "itsm.requests",
                    "app.observed_grants",
                )
            ]
        )

    def test_delegation(self):
        for field, value in (
            ("sponsor_person_id", None),
            ("sponsor_person_id", "P012"),
            ("agent_id", "foreign"),
            ("tool", "shell"),
            ("action", "write"),
            ("system_id", "SYS999"),
            ("valid_until", CLOCK),
            ("approval_id", "missing"),
            ("context", "foreign"),
        ):
            with self.subTest(field=field, value=value):
                self.reject(("local.agents", {"principal_id": "AGT01"}, {field: value}))
        self.reject(
            ("identity.bindings", {"principal_id": "AGT01"}, {"agent_id": None})
        )
        self.reject(
            ("local.workload", {"principal_id": "AGT01"}, {"context": "foreign"})
        )

    def test_coordinated_delegation_changes(self):
        key = {"principal_id": "AGT01"}
        self.reject(
            ("local.agents", key, {"context": "alternate"}),
            ("local.workload", key, {"context": "alternate"}),
        )
        self.reject(
            ("local.agents", key, {"agent_id": "other"}),
            ("identity.bindings", key, {"agent_id": "other"}),
        )
        self.reject(
            ("local.agents", key, {"action": "write"}),
            ("local.scopes", key, {"actions": ["write"]}),
            ("app.observed_grants", key, {"actions": ["write"]}),
        )
        other = next(
            r for r in self.snapshot["local.agents"] if r["principal_id"] == "AGT02"
        )
        self.reject(("local.agents", key, {"approval_id": other["approval_id"]}))

    def test_named_action_limits(self):
        for slot in self.snapshot["local.privilege"]:
            if slot["state"] != "eligible_pending_paw":
                continue
            for actions in (
                ["change_credentials"],
                [*slot["actions"], "grant_consent"],
            ):
                with self.subTest(slot=slot["slot"], actions=actions):
                    self.reject(
                        (
                            "local.privilege",
                            {"slot": slot["slot"]},
                            {"actions": actions},
                        )
                    )

    def test_emergency_action_limits(self):
        for key in ("ADM14", "ADM15"):
            for actions in (["routine_admin"], ["emergency_recovery", "routine_admin"]):
                self.reject(("local.privilege", {"slot": key}, {"actions": actions}))

    def test_emergency_custody(self):
        for person in ("MISSING", "P012", "P002", "P001"):
            self.reject(
                (
                    "local.custody",
                    {"principal_id": "ADM14", "custodian_person_id": "P004"},
                    {"custodian_person_id": person},
                )
            )
        for key in ("ADM15", "ADM01", "MISSING"):
            self.reject(
                ("local.custody", {"principal_id": "ADM14"}, {"principal_id": key})
            )
        for delta in (-1, 1):
            rows = deepcopy(self.snapshot)
            edges = rows["local.custody"]
            if delta < 0:
                edges.pop()
            else:
                edges.append(edges[-1])
            with self.assertRaisesRegex(ValueError, "emergency custody"):
                reconcile(rows)

    def test_enabled_emergency_objects(self):
        for b in self.snapshot["identity.bindings"]:
            if b["principal_id"] in ("ADM14", "ADM15"):
                self.reject(
                    (
                        "graph.users",
                        {"id": b["provider_object_id"]},
                        {"accountEnabled": False},
                    )
                )

    def test_workload_classification(self):
        for key in ("SVC01", "APP01", "AGT01"):
            credential = "application" if key == "SVC01" else "noninteractive"
            selector = {"principal_id": key}
            self.reject(("local.workload", selector, {"credential_kind": credential}))
            self.reject(
                (
                    "local.workload",
                    selector,
                    {"mode": "app_only" if key != "APP01" else "agent"},
                )
            )
        self.reject(
            ("local.workload", {"principal_id": "AGT01"}, {"mode": "app_only"}),
            (
                "identity.bindings",
                {"principal_id": "AGT01"},
                {"account_class": "application_service_principal"},
            ),
            ("local.workload", {"principal_id": "APP01"}, {"mode": "agent"}),
            (
                "identity.bindings",
                {"principal_id": "APP01"},
                {"account_class": "agent_associated_principal"},
            ),
        )

    def test_directory_manager_edges(self):
        edges = self.snapshot["graph.managers"]
        for target in (
            "MISSING",
            uid("object", "A01"),
            uid("object", "A02"),
            edges[0]["user_id"],
        ):
            self.reject(("graph.managers", {}, {"manager_id": target}))
        for user in (
            uid("object", "USR-P001"),
            uid("object", "A01"),
            edges[1]["user_id"],
        ):
            self.reject(("graph.managers", {}, {"user_id": user}))

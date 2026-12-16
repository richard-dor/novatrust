"""Approved S1 inputs and mutations, independent of S0 evaluation."""

import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from jsonschema import Draft202012Validator, ValidationError

from novatrust.blueprint import APPROVED, validate_blueprint
from novatrust.blueprint_schema import BLUEPRINT
from novatrust.contracts import load


class Blueprint(unittest.TestCase):
    def setUp(self):
        self.config = load(APPROVED)

    def reject(self, changes, error=ValueError):
        for path, value in changes.items():
            with self.subTest(path=path):
                config = load(APPROVED)
                target = config
                *keys, last = path.split(".")
                for key in keys:
                    target = target[int(key) if key.isdigit() else key]
                target[int(last) if last.isdigit() else last] = value
                with self.assertRaises(error):
                    validate_blueprint(config)

    def test_handoff(self):
        self.assertEqual(
            hashlib.sha256(APPROVED.read_bytes()).hexdigest(),
            "c3ebdddd24cc987c9166d56dcc84660236eafa4056c0347bcd23c4d5014aba62",
        )
        Draft202012Validator.check_schema(BLUEPRINT)
        result = validate_blueprint(self.config)
        self.assertEqual(
            result,
            {
                "employees": 250,
                "executives": 7,
                "departments": 12,
                "identities": 370,
                "endpoints": 340,
                "aws_accounts": 9,
                "repositories": 12,
                "systems": 16,
                "services": 7,
                "merchants": 700,
                "eligible_usd": 5700000000,
                "subscriptions_usd": 27000000,
                "fees_usd": 20100000,
                "revenue_usd": 50000000,
                "cost_usd": 45500000,
                "surplus_usd": 4500000,
            },
        )

    def test_packaged_reference_drift(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "unapproved.json"
            self.config["systems"][15]["owner"] = "P006"
            path.write_text(json.dumps(self.config))
            with (
                patch("novatrust.blueprint.APPROVED", path),
                self.assertRaisesRegex(ValueError, "packaged S1"),
            ):
                validate_blueprint(self.config)

    def test_registries_unordered(self):
        self.config["anchor_people"].reverse()
        self.config["commercial_model"]["segments"].reverse()
        self.assertEqual(validate_blueprint(self.config)["employees"], 250)

    def test_closed_schema(self):
        self.reject(
            {
                "blueprint_version": "1.1",
                "synthetic": False,
                "assessment_date": "2026-02-30",
                "domain": "example.com",
                "seed": True,
                "extra": None,
                "systems.0.lane": "unclassified",
                "identity_counts.extra": 1,
                "departments.0.team_allocations.CEO": 0,
                "commercial_model.currency": "EUR",
                "commercial_model.segments.0.accounts": "500",
            },
            ValidationError,
        )

    def test_duplicates(self):
        self.reject(
            {
                "anchor_people.1.id": "P001",
                "systems.1.id": "SYS001",
                "departments.1.id": "EXEC",
                "commercial_model.segments.1.id": "SEG001",
                "commercial_model.business_services.1.id": "BS001",
                "commercial_model.customer_actors.1.actor_id": "C001",
                "aws.accounts.1.id": "AWS001",
                "github_repositories.1.name": "orion-payment-api",
            }
        )

    def test_population(self):
        self.reject(
            {
                "enterprise.active_employees": 251,
                "enterprise.departed_people": 26,
                "departments.1.active_headcount": 94,
                "identity_counts.guest_user": 21,
                "endpoint_counts.shared_spare": 9,
                "departments.1.team_allocations.Software Engineering": 39,
            }
        )
        self.reject(
            {
                "executive_ids": self.config["executive_ids"][:-1],
                "aws.accounts": [],
                "github_repositories": self.config["github_repositories"][:-1],
            },
            ValidationError,
        )

    def test_balanced_drift(self):
        teams = self.config["departments"][1]["team_allocations"]
        teams["Software Engineering"] -= 1
        teams["AI & Automation"] += 1
        with self.assertRaisesRegex(ValueError, "team_allocations"):
            validate_blueprint(self.config)

    def test_membership(self):
        self.reject(
            {
                "departments.1.accountable_person": "P001",
                "anchor_people.2.department": "IT",
                "anchor_team_assignments.P003": "CEO",
                "anchor_team_assignments.P012": "IT Operations Manager",
                "executive_ids.1": "P003",
                "anchor_people.1.role": "Analyst",
                "anchor_people.0.active": False,
                "reserved_legacy_accounts.0.person": "P005",
                "anchor_people.9.manager": "P001",
            }
        )

    def test_manager_graph(self):
        for manager in ("P003", "P002", "P012", "P999", None):
            with self.subTest(manager=manager):
                self.reject({"anchor_people.1.manager": manager})

    def test_governance(self):
        self.reject(
            {
                "governance.second_line_departments": ["SEC"],
                "governance.second_line_lead": "P004",
                "governance.audit_functional_reporting.P016": "P001",
                "governance.audit_administrative_reporting.P016": "COMMITTEE001",
                "anchor_people.15.manager": "P006",
                "anchor_people.5.manager": "P004",
            }
        )

    def test_owners(self):
        self.reject(
            {
                "systems.0.owner": "P007",
                "systems.9.owner": "P999",
                "systems.11.owner": "P004",
                "systems.15.owner": "P006",
                "commercial_model.business_services.0.owner": "P015",
                "commercial_model.business_services.1.owner": "P012",
                "commercial_model.payment_boundary.contract_owner": "P999",
                "commercial_model.business_services.6.systems.0": "SYS999",
            }
        )

    def test_actor_scope(self):
        self.reject(
            {
                "commercial_model.customer_actors.0.actor_id": "X001",
                "commercial_model.customer_actors.1.segment": "SEG001",
                "commercial_model.customer_actors.2.segment": "SEG999",
                "commercial_model.customer_actors.1.included_in_active_accounts": False,
                "commercial_model.customer_actors.2.included_in_active_accounts": True,
            }
        )

    def test_financial_shape(self):
        self.reject(
            {
                "commercial_model.segments.1.orchestration_fee_bps": 40.5,
                "commercial_model.eligible_average_transaction_usd": 0,
                "commercial_model.professional_services_annual_usd": -1,
                "commercial_model.segments.0.monthly_platform_fee_per_account_usd": False,
            },
            ValidationError,
        )

    def test_financial_reconciliation(self):
        self.reject(
            {
                "commercial_model.segments.0.accounts": 501,
                "commercial_model.segments.1.annual_eligible_volume_per_account_usd": 12000001,
                "commercial_model.segments.1.orchestration_fee_bps": 39,
                "commercial_model.segments.1.monthly_platform_fee_per_account_usd": 4999,
                "commercial_model.professional_services_annual_usd": 2900001,
                "commercial_model.annual_operating_costs_usd.cloud_and_third_party_technology": 4500001,
            }
        )

    def test_cli(self):
        command = [sys.executable, "-m", "novatrust.blueprint"]
        result = subprocess.run(command, capture_output=True, check=True)
        self.assertIn(b"VALID ORION-ENTERPRISE-S1", result.stdout)
        schema = subprocess.run(command + ["--schema"], capture_output=True, check=True)
        self.assertEqual(json.loads(schema.stdout), BLUEPRINT)
        with TemporaryDirectory() as folder:
            path = Path(folder) / "invalid.json"
            self.config["anchor_people"][1]["manager"] = "P003"
            for raw in ("{", '{"id":1,"id":2}', "NaN", "{}", json.dumps(self.config)):
                path.write_text(raw)
                result = subprocess.run(
                    command + [path], capture_output=True, check=False
                )
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
                self.assertNotIn(b"Traceback", result.stderr)

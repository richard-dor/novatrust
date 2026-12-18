"""NVT-27 C1 contract-family and Orion approval boundaries."""

import json
import subprocess
import sys
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from jsonschema import Draft202012Validator, ValidationError

from novatrust import control_catalog
from novatrust.blueprint import APPROVED, validate_blueprint, validate_generic_blueprint
from novatrust.blueprint_schema import BLUEPRINT, GENERIC_BLUEPRINT
from novatrust.contracts import load

FOOTLIGHT = Path(__file__).parent / "fixtures/footlight.v1.json"


class GenericBlueprint(unittest.TestCase):
    def setUp(self):
        self.data = load(FOOTLIGHT)

    def reject(self, changes, error=ValueError):
        for path, value in changes.items():
            with self.subTest(path=path, value=value):
                config = deepcopy(self.data)
                target = config
                *keys, leaf = path.split(".")
                for key in keys:
                    target = target[int(key) if key.isdigit() else key]
                target[leaf] = value
                with self.assertRaises(error):
                    validate_generic_blueprint(config)

    def test_contracts(self):
        Draft202012Validator.check_schema(GENERIC_BLUEPRINT)
        self.assertNotEqual(BLUEPRINT["$id"], GENERIC_BLUEPRINT["$id"])
        orion = load(APPROVED)
        self.assertEqual(validate_generic_blueprint(orion), validate_blueprint(orion))
        with self.assertRaises(ValidationError):
            validate_blueprint(self.data)

    def test_independent_totals(self):
        original = deepcopy(self.data)
        with (
            patch("novatrust.blueprint.load", side_effect=AssertionError),
            patch("novatrust.blueprint.APPROVED", None),
        ):
            totals = validate_generic_blueprint(self.data)
        self.assertEqual(self.data, original)
        self.assertEqual(
            totals,
            {
                "employees": 18,
                "executives": 1,
                "departments": 3,
                "identities": 26,
                "endpoints": 22,
                "aws_accounts": 2,
                "repositories": 1,
                "systems": 2,
                "services": 1,
                "merchants": 200,
                "eligible_usd": 100_000_000,
                "subscriptions_usd": 1_560_000,
                "fees_usd": 200_000,
                "revenue_usd": 1_800_000,
                "cost_usd": 1_600_000,
                "surplus_usd": 200_000,
            },
        )

    def test_closed_versions(self):
        self.reject(
            {
                "blueprint_version": "1.3",
                "synthetic": False,
                "domain": "example.org",
                "identity_counts.unexpected": 1,
                "enterprise.active_employees": True,
                "commercial_model.currency": "GBP",
                "commercial_model.segments": [],
                "commercial_model.version": "1.1",
                "executive_ids": ["LEAD", "LEAD"],
            },
            ValidationError,
        )

    def test_duplicate_identifiers_with_different_payloads(self):
        self.reject(
            {
                "anchor_people.1.id": "LEAD",
                "systems.0.id": "DESK",
                "departments.1.id": "HOUSE",
                "aws.accounts.0.id": "TICKET",
                "commercial_model.business_services.0.id": "SEATS",
            }
        )

    def test_manager_graph(self):
        for manager in ("DEV", "BOX", "PAST", "UNKNOWN", None):
            self.reject({"anchor_people.1.manager": manager})
        self.reject({"anchor_people.0.manager": "BOX", "executive_ids": ["RISK"]})

    def test_active_leadership_and_ownership(self):
        self.reject(
            {
                "departments.0.accountable_person": "PAST",
                "departments.1.accountable_person": "DEV",
                "systems.0.owner": "PAST",
                "commercial_model.business_services.0.owner": "PAST",
                "commercial_model.payment_boundary.technical_owner": "PAST",
                "executive_ids": ["LEAD", "PAST"],
            }
        )

    def test_references(self):
        self.reject(
            {
                "commercial_model.business_services.0.systems": ["MISSING"],
                "commercial_model.customer_actors.0.actor_id": "UNKNOWN",
                "commercial_model.customer_actors.0.segment": None,
                "reserved_legacy_accounts.0.person": "UNKNOWN",
                "anchor_people.5.department": "UNKNOWN",
                "reviewed_mapped_source_minimum": 4,
            }
        )

    def test_governance(self):
        self.reject(
            {
                "governance.third_line_departments": ["CHECKS"],
                "governance.second_line_lead": "BOX",
                "governance.audit_functional_reporting.AUD": "LEAD",
                "governance.audit_administrative_reporting.AUD": "PANEL",
                "governance.board_id": "PANEL",
                "governance.audit_committee_id": "DEV",
            }
        )

    def test_seats(self):
        self.reject(
            {
                "departments.0.team_allocations.Booking": 7,
                "anchor_team_assignments.BOX": "Management",
                "anchor_team_assignments.DEV": "Audit",
                "anchor_team_assignments.PAST": "Booking",
                "enterprise.active_employees": 19,
            }
        )

    def test_inventory(self):
        self.reject(
            {
                "identity_counts.employee_user": 19,
                "identity_counts.departed_user": 1,
                "endpoint_counts.windows_laptop": 8,
            }
        )
        self.data["enterprise"]["departed_people"] = 0
        self.data["identity_counts"]["departed_user"] = 0
        with self.assertRaisesRegex(ValueError, "departed anchors"):
            validate_generic_blueprint(self.data)

    def test_customer_capacity(self):
        model = self.data["commercial_model"]
        model["segments"][0]["accounts"] = 1
        self.data["external_actors"].append({"id": "TENT", "role": "Circus"})
        model["customer_actors"].append(
            dict(model["customer_actors"][0], actor_id="TENT")
        )
        with self.assertRaisesRegex(ValueError, "customer population"):
            validate_generic_blueprint(self.data)

    def test_whole_dollar_fees_after_aggregation(self):
        segments = self.data["commercial_model"]["segments"]
        segments[0].update(accounts=1, annual_eligible_volume_per_account_usd=250)
        with self.assertRaisesRegex(ValueError, "fractional"):
            validate_generic_blueprint(self.data)
        segments.append(dict(segments[0], id="CLUB"))
        self.assertEqual(validate_generic_blueprint(self.data)["fees_usd"], 1)

    def test_integer_precision(self):
        segment = self.data["commercial_model"]["segments"][0]
        segment["monthly_platform_fee_per_account_usd"] = 2**53 + 1
        totals = validate_generic_blueprint(self.data)
        self.assertEqual(totals["subscriptions_usd"], 2400 * (2**53 + 1))
        self.reject(
            {
                "commercial_model.segments.0.accounts": 200.0,
                "enterprise.active_employees": 18.0,
            }
        )

    def test_balanced_drift_and_b1(self):
        orion = load(APPROVED)
        endpoints = orion["endpoint_counts"]
        endpoints["windows_laptop"] -= 1
        endpoints["macos_laptop"] += 1
        self.assertEqual(validate_generic_blueprint(orion)["endpoints"], 340)
        with self.assertRaisesRegex(ValueError, "endpoint_counts"):
            validate_blueprint(orion)
        catalog = control_catalog.read_catalog(control_catalog.SAMPLE)
        with (
            patch.object(control_catalog, "load", return_value=orion),
            self.assertRaisesRegex(ValueError, "endpoint_counts"),
        ):
            control_catalog.validate_catalog(catalog)

    def test_legacy_bindings_only_in_strict_path(self):
        for table, field, value, message in (
            ("reserved_legacy_accounts", "person", "P005", "legacy account"),
            ("systems", "owner", "P007", "legacy ownership"),
        ):
            orion = load(APPROVED)
            orion[table][0][field] = value
            validate_generic_blueprint(orion)
            with self.assertRaisesRegex(ValueError, message):
                validate_blueprint(orion)

    def test_packaged_pin_checks_original_bytes(self):
        with TemporaryDirectory() as folder:
            changed = Path(folder) / "changed.json"
            changed.write_bytes(APPROVED.read_bytes().replace(b"\n", b"\r\n"))
            with (
                patch("novatrust.blueprint.APPROVED", changed),
                self.assertRaisesRegex(ValueError, "packaged S1"),
            ):
                validate_blueprint(load(APPROVED))

    def test_cli_explicit_mode(self):
        cmd = [sys.executable, "-m", "novatrust.blueprint"]
        strict = subprocess.run(cmd + [FOOTLIGHT], capture_output=True, check=False)
        self.assertEqual(strict.returncode, 2)
        self.assertFalse(strict.stdout)
        self.assertIn(b"schema violation", strict.stderr)
        generic = subprocess.run(
            cmd + ["--generic", FOOTLIGHT], capture_output=True, check=True
        )
        self.assertIn(b"GENERIC VALID FOOTLIGHT-BOX-OFFICE", generic.stdout)
        schema = subprocess.run(
            cmd + ["--generic", "--schema"], capture_output=True, check=True
        )
        self.assertEqual(json.loads(schema.stdout), GENERIC_BLUEPRINT)

    def test_identifier_never_selects_policy(self):
        self.data["id"] = load(APPROVED)["id"]
        validate_generic_blueprint(self.data)
        with self.assertRaises(ValidationError):
            validate_blueprint(self.data)
        orion = load(APPROVED)
        orion["id"] = "FOOTLIGHT-BOX-OFFICE"
        validate_generic_blueprint(orion)
        with self.assertRaisesRegex(ValueError, "approved S1 mismatch"):
            validate_blueprint(orion)

    def test_reserved_slots_within_existing_populations(self):
        orion = load(APPROVED)
        self.assertEqual(validate_blueprint(orion)["identities"], 370)
        self.assertEqual(validate_generic_blueprint(self.data)["identities"], 26)
        self.data["reserved_legacy_accounts"].extend(
            [
                {"id": "STD", "person": "DEV", "privileged": False},
                {"id": "ADMIN", "person": "DEV", "privileged": True},
                {"id": "OPS", "person": "BOX", "privileged": True},
            ]
        )
        self.assertEqual(validate_generic_blueprint(self.data)["identities"], 26)

    def test_reserved_admin_budget(self):
        orion = load(APPROVED)
        orion["identity_counts"]["admin_user"] = 0
        with self.assertRaisesRegex(ValueError, "admin_user budget"):
            validate_generic_blueprint(orion)
        for person in ("DEV", "BOX", "LEAD"):
            self.data["reserved_legacy_accounts"].append(
                {"id": "ADMIN-" + person, "person": person, "privileged": True}
            )
        with self.assertRaisesRegex(ValueError, "admin_user budget"):
            validate_generic_blueprint(self.data)

    def test_reserved_ordinary_budgets(self):
        self.data["reserved_legacy_accounts"].append(
            {"id": "STAFF", "person": "DEV", "privileged": False}
        )
        for kind in ("employee_user", "departed_user"):
            with (
                self.subTest(kind=kind),
                self.assertRaisesRegex(ValueError, kind + " budget"),
            ):
                config = deepcopy(self.data)
                config["identity_counts"][kind] = 0
                validate_generic_blueprint(config)

    def test_departed_admin_unsupported(self):
        self.data["reserved_legacy_accounts"][0]["privileged"] = True
        with self.assertRaisesRegex(ValueError, "departed"):
            validate_generic_blueprint(self.data)

    def test_conflicting_reserved_bindings(self):
        for person, privileged in (("PAST", False), ("BOX", False), ("DEV", True)):
            with self.subTest(person=person):
                self.data["reserved_legacy_accounts"] = [
                    {"id": key, "person": person, "privileged": privileged}
                    for key in ("ONE", "TWO")
                ]
                with self.assertRaisesRegex(ValueError, "conflicting reserved"):
                    validate_generic_blueprint(self.data)
        self.data["reserved_legacy_accounts"][1].update(id="ONE", person="BOX")
        with self.assertRaisesRegex(ValueError, "duplicate id"):
            validate_generic_blueprint(self.data)

    def test_scale_order_and_unit_baseline(self):
        for factors in ((2, 3, 6), (1, 1, 6), (1, 3, 3), (1, 6, 3)):
            with (
                self.subTest(factors=factors),
                self.assertRaisesRegex(ValueError, "scale"),
            ):
                self.data["scale_profiles"] = dict(
                    zip(("S1", "S2", "S3"), factors, strict=True)
                )
                validate_generic_blueprint(self.data)

    def test_invalid_scale_numbers(self):
        for factor in (0, -1, 2.5, True, "3"):
            self.reject({"scale_profiles.S2": factor}, ValidationError)
        self.reject({"scale_profiles.S2": 3.0})

    def test_strict_scale_factors(self):
        orion = load(APPROVED)
        self.assertEqual(orion["scale_profiles"], {"S1": 1, "S2": 10, "S3": 100})
        self.assertEqual(self.data["scale_profiles"], {"S1": 1, "S2": 3, "S3": 6})
        orion["scale_profiles"] = self.data["scale_profiles"]
        validate_generic_blueprint(orion)
        with self.assertRaisesRegex(ValueError, "scale_profiles"):
            validate_blueprint(orion)

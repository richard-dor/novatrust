"""Public synthetic projection and fail-closed cross-lane checks."""

import unittest
from collections import Counter
from copy import deepcopy

from development.population.evaluate import checks, exposure
from development.population.snapshot import SERVICES, normalize, snapshot
from novatrust.identity import APPROVED, CLOCK, SEED, digest, load


class Population(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bp = load(APPROVED)
        cls.raw = snapshot(cls.bp, SEED, CLOCK)

    def setUp(self):
        self.raw_copy = deepcopy(self.raw)
        self.tables = normalize(self.raw_copy, self.bp)
        self.user = self.tables["graph.users"][
            self.tables["identity.bindings"]["A01"]["provider_object_id"]
        ]
        self.session = dict(principal="A01", checked=CLOCK, federated_id=self.user["id"],
                            membership=True, repo="REPO001", workflow="REPO001/0",
                            role="deployer", approved=True, approver="P006", active=False)

    def test_replay_and_counts(self):
        self.assertEqual(digest(self.raw), digest(snapshot(self.bp, SEED, CLOCK)))
        self.assertEqual(len(self.tables["devices"]), 340)
        self.assertEqual(len(self.tables["aws.accounts"]), 9)
        self.assertEqual(len(self.tables["github.repos"]), 12)
        self.assertEqual(len(self.tables["resources"]), 12 * 2 * len(SERVICES))
        rows = list(checks(self.tables))
        self.assertEqual(len({(key, name) for key, name, _ in rows}), len(rows))
        counts = Counter(outcome for _, _, outcome in rows)
        self.assertEqual(counts, {"PASS": 8492, "NOT_APPLICABLE": 10, "HUMAN_REVIEW": 96})

    def test_population_errors(self):
        for name in ("devices", "resources", "workflows", "trusts", "itsm.approvals"):
            self.raw_copy[name].append(self.raw_copy[name][0])
            with self.assertRaises(ValueError):
                normalize(self.raw_copy, self.bp)
            self.raw_copy[name].pop()
        self.raw_copy["resources"][0]["links"] = ["absent"]
        with self.assertRaises(ValueError):
            normalize(self.raw_copy, self.bp)

    def test_missing_and_malformed(self):
        d = self.raw_copy["devices"][0]
        d.pop("encrypted")
        d["managed"] = 1
        self.raw_copy["resources"][0]["checked"] = "yesterday"
        results = {(k, test): state for k, test, state in checks(self.tables)}
        for key in ("endpoint/encrypted", "endpoint/managed"):
            self.assertEqual(results[d["id"], key], "UNKNOWN")
        self.assertEqual(results[self.raw_copy["resources"][0]["id"], "cloud/monitored"], "UNKNOWN")

    def test_revocation_requires_both(self):
        self.assertEqual(exposure(self.tables, self.session), "PASS")
        self.user["accountEnabled"] = True
        self.assertEqual(exposure(self.tables, self.session), "FAIL")
        self.user["accountEnabled"] = False
        self.session["active"] = True
        self.assertEqual(exposure(self.tables, self.session), "FAIL")

    def test_broken_path(self):
        for field, value in (("repo", "other"), ("approver", "P012"), ("active", 0),
                             ("approved", False), ("federated_id", "missing")):
            self.assertEqual(exposure(self.tables, dict(self.session, **{field: value})), "UNKNOWN")
        trust = self.tables["trusts"]["REPO001/0"]
        for field in ("subject", "issuer", "audience", "role", "target", "action"):
            original = trust[field]
            trust[field] = "other"
            self.assertEqual(exposure(self.tables, self.session), "UNKNOWN")
            trust[field] = original
        self.user["employeeId"] = "different"
        self.assertEqual(exposure(self.tables, self.session), "UNKNOWN")

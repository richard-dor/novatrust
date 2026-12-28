"""Bounded fixtures over the approved C2 population. No provider connections."""

from collections import Counter
from random import Random

from novatrust.blueprint import validate_blueprint
from novatrust.identity import CLOCK, generate

SERVICES = (
    "dns", "edge", "waf", "alb", "fargate", "aurora", "sqs", "s3",
    "iam", "kms", "cloudtrail", "config", "guardduty", "security-hub",
    "inspector", "secrets", "backup",
)


LINKS = {"dns": ["edge"], "edge": ["waf"], "waf": ["alb"],
         "alb": ["fargate"], "fargate": ["aurora", "sqs", "s3", "secrets"],
         "aurora": ["kms", "backup"], "s3": ["kms", "backup"],
         "iam": ["cloudtrail"], "security-hub": ["guardduty", "inspector", "config"]}


def snapshot(bp, seed, clock, devices=1, workloads=1):
    validate_blueprint(bp)
    if clock != CLOCK or any(type(n) is not int or not 1 <= n <= 100
                             for n in (devices, workloads)):
        raise ValueError("unsupported clock or scale")
    raw = generate(seed)
    people = sorted(r["person_id"] for r in raw["hr.people"]
                    if r["employment_status"] == "active")
    Random(seed).shuffle(people)
    production = next(s for s in bp["systems"] if s["lane"] == "production")
    owner = production["owner"]
    accounts = bp["aws"]["accounts"]
    account = next(a["id"] for a in accounts if a["name"] == "production")
    repos = bp["github_repositories"]
    raw["aws.accounts"] = accounts
    raw["github.repos"] = [dict(r, owner=owner, branch="main", protected=True)
                           for r in repos]
    raw["devices"] = []
    raw["resources"] = []
    raw["workflows"] = []
    raw["trusts"] = []
    for family, count in bp["endpoint_counts"].items():
        for i in range(count * devices):
            spare = family == "shared_spare"
            raw["devices"].append(dict(
                id=f"device/{family}/{i}", family=family, version="synthetic-1",
                custodian=owner, assigned=None if spare else people[i % len(people)],
                lifecycle="spare" if spare else "issued", managed=True,
                encrypted=True, patched=True, edr=True, compliant=True, checked=clock,
            ))
    for repo in repos:
        for i in range(workloads):
            key = f"{repo['id']}/{i}"
            subject = f"{repo['id']}:environment:production"
            raw["workflows"].append(dict(id=key, repo=repo["id"], branch="main",
                                         environment="production", permission="deploy",
                                         trust=key, subject=subject))
            role = f"role/{key}"
            raw["trusts"].append(dict(id=key, issuer="synthetic-github",
                                      audience="synthetic-sts", subject=subject,
                                      account=account, role=role, action="deploy",
                                      target=f"{key}/primary/fargate"))
            for site in ("primary", "recovery"):
                prefix = f"{key}/{site}/"
                for kind in SERVICES:
                    raw["resources"].append(dict(
                        id=prefix+kind, kind=kind, account=account,
                        region=bp["aws"][site+"_region"], site=site,
                        owner=owner, service=production["id"], workflow=key,
                        links=[prefix+k for k in LINKS.get(kind, [])],
                        private=kind not in ("edge", "dns", "waf", "alb"),
                        monitored=True, checked=clock,
                    ))
    return raw


def index(rows, field):
    result = {row[field]: row for row in rows}
    if len(result) != len(rows) or any(not isinstance(k, str) or not k for k in result):
        raise ValueError("duplicate or invalid key")
    return result


def normalize(raw, bp, devices=1, workloads=1):
    keys = {"hr.people": "person_id", "identity.bindings": "principal_id",
            "graph.users": "id", "itsm.requests": "request_id",
            "itsm.approvals": "approval_id", "app.observed_grants": "grant_id",
            "local.scopes": "scope_id", "aws.accounts": "id", "github.repos": "id",
            "devices": "id", "workflows": "id", "trusts": "id", "resources": "id"}
    tables = {name: index(raw[name], field) for name, field in keys.items()}
    if Counter(r["family"] for r in raw["devices"]) != {
            k: v * devices for k, v in bp["endpoint_counts"].items()}:
        raise ValueError("endpoint population")
    for name, expected in (("aws.accounts", bp["aws"]["accounts"]),
                           ("github.repos", bp["github_repositories"])):
        if set(tables[name]) != {row["id"] for row in expected}:
            raise ValueError(name)
    paths = {f"{repo}/{i}" for repo in tables["github.repos"] for i in range(workloads)}
    if tables["workflows"].keys() != paths or tables["trusts"].keys() != paths:
        raise ValueError("workflow population")
    if len(tables["resources"]) != len(paths) * 2 * len(SERVICES):
        raise ValueError("resource population")
    if len(tables["identity.bindings"]) != sum(bp["identity_counts"].values()):
        raise ValueError("identity population")
    for link in bp["reserved_legacy_accounts"]:
        if tables["identity.bindings"][link["id"]]["person_id"] != link["person"]:
            raise ValueError("legacy binding")
    for row in raw["resources"]:
        if (row["workflow"] not in paths or row["site"] not in ("primary", "recovery")
                or row["kind"] not in SERVICES or row["account"] not in tables["aws.accounts"]
                or row["id"] != "/".join((row["workflow"], row["site"], row["kind"]))
                or row["region"] != bp["aws"][row["site"] + "_region"]
                or row["links"] != [row["id"].rsplit("/", 1)[0] + "/" + kind
                                    for kind in LINKS.get(row["kind"], [])]):
            raise ValueError("broken resource reference")
    return tables

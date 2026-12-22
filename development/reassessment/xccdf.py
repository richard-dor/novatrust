"""Read only the fictional XCCDF 1.2 TestResult subset used in this exercise."""

import json
import re
from datetime import date
from hashlib import sha256
from xml.etree import ElementTree as ET

from .review import ROOT, compare, fixtures, normalize

NS = "{http://checklists.nist.gov/xccdf/1.2}"
PREFIX = "xccdf_org.example_"


def parse(raw, scope):
    if (not isinstance(raw, bytes) or len(raw) > 32768 or not raw.isascii() or b"\x00" in raw
            or any(marker in raw for marker in (b"<!", b"<?", b"&"))):
        raise ValueError("unsupported XML input")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        raise ValueError("malformed XML") from exc
    if (root.tag != NS + "TestResult" or set(root.attrib) != {"id", "end-time", "version"}
            or (root.text or "").strip() or len(root) < 2):
        raise ValueError("invalid result envelope")
    stamp = root.attrib["end-time"]
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T00:00:00Z", stamp):
        raise ValueError("expected exercise cutoff")
    run = root.attrib["id"]
    if not run.startswith(PREFIX + "testresult_"):
        raise ValueError("unknown result identifier")
    profile, target, *items = root
    if (profile.tag != NS + "profile" or profile.attrib != {"idref": PREFIX + "profile_" + scope["profile"]}
            or len(profile) or (profile.text or "").strip()
            or target.tag != NS + "target" or target.attrib or len(target)
            or target.text not in scope["assets"]
            or any((node.tail or "").strip() for node in root)):
        raise ValueError("invalid profile or target")
    records = []
    for item in items:
        ref = item.get("idref", "")
        if (item.tag != NS + "rule-result" or set(item.attrib) != {"idref"}
                or not ref.startswith(PREFIX + "rule_") or (item.text or "").strip()
                or len(item) != 1 or item[0].tag != NS + "result" or item[0].attrib
                or len(item[0]) or (item[0].tail or "").strip()):
            raise ValueError("invalid rule result")
        records.append(dict(asset=target.text, rule=ref.removeprefix(PREFIX + "rule_"),
                            result=item[0].text))
    scan = dict(id=run.removeprefix(PREFIX + "testresult_"), date=stamp[:10],
                profile=scope["profile"], edition=root.attrib["version"], records=records)
    normalize(scan, scope)
    return scan


def exercise():
    _, inventory, first, last = fixtures()
    scope = inventory["M21"]
    scans, hashes = [], {}
    for name, reference in (("baseline.xml", first), ("retest.xml", last)):
        path = ROOT / name
        if path.is_symlink() or not path.is_file():
            raise ValueError("invalid fixture")
        with path.open("rb") as stream:
            raw = stream.read(32769)
        scan = parse(raw, scope)
        if scan != reference["M21"]:
            raise ValueError("projection mismatch")
        scans.append(scan)
        hashes[name] = sha256(raw).hexdigest()
    return dict(synthetic=True, sha256=hashes,
                review=compare("M21", scope, *scans, date(2026, 12, 15)))


if __name__ == "__main__":
    print(json.dumps(exercise(), indent=2))

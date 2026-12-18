"""Build a deterministic miniature XLSX without bundling third-party files."""

import io
import json
from pathlib import Path
from xml.sax.saxutils import escape
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).parent / "fixtures/scf"
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
TYPES = "application/vnd.openxmlformats-officedocument.spreadsheetml."


def sheets():
    return {
        "SCF 2026.4": [
            [
                "Exercise key",
                "Label",
                "Instruction",
                "Toy rules",
                "Old key",
                "Other measure",
                "Other label",
                "Other detail",
                "Reason",
                "Fit",
                "Hazard",
            ],
            [
                "LAB-A",
                "Inspect the lantern",
                "Inspect the lantern before opening the shed.",
                "00.01(a), B",
                "Old A",
                "B",
                "Spare",
                "Keep spare",
                "Dark",
                "Trial",
                "Dim",
            ],
            ["LAB-B", "Return the key", "Return the shed key after closing."],
        ],
        "Focal Documents (FD)": [["Publisher key"], ["LAB-PUB"]],
        "SCF Domains & Principles": [["Area key"], ["LAB-AREA"]],
        "Evidence Request List 2026.4": [["Request key"], ["LAB-LOG"]],
        "Assessment Objectives 2026.4": [["Check key"], ["LAB-CHECK"]],
        "Change Overview": [["Toy changes"], ["Exercise added"]],
        "STRM Errata": [["Toy corrections"], ["Review wording"]],
        "Spare": [["Ignored"]],
    }


def workbook(rows=None, change=None):
    parts = {}
    names = links = types = ""
    for i, (name, records) in enumerate((rows or sheets()).items(), 1):
        names += f'<sheet name="{escape(name)}" sheetId="{i}" r:id="rId{i}"/>'
        links += f'<Relationship Id="rId{i}" Type="{REL}/worksheet" Target="worksheets/sheet{i}.xml"/>'
        types += f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="{TYPES}worksheet+xml"/>'
        body = ""
        for n, record in enumerate(records, 4):
            cells = "".join(
                f'<c r="{chr(66 + j)}{n}" t="inlineStr"><is><t>{escape(item)}</t></is></c>'
                for j, item in enumerate(record)
            )
            body += f'<row r="{n}">{cells}</row>'
        parts[f"xl/worksheets/sheet{i}.xml"] = (
            f'<worksheet xmlns="{NS}"><sheetData>{body}</sheetData></worksheet>'
        )
    parts["xl/workbook.xml"] = (
        f'<workbook xmlns="{NS}" xmlns:r="{REL}"><sheets>{names}</sheets></workbook>'
    )
    parts["xl/_rels/workbook.xml.rels"] = (
        f'<Relationships xmlns="{PKG}">{links}</Relationships>'
    )
    parts["_rels/.rels"] = (
        f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" Type="{REL}/officeDocument" Target="xl/workbook.xml"/></Relationships>'
    )
    parts["[Content_Types].xml"] = (
        f'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="{TYPES}sheet.main+xml"/>{types}</Types>'
    )
    if change:
        change(parts)
    result = io.BytesIO()
    with ZipFile(result, "w") as book:
        for key, value in parts.items():
            book.writestr(ZipInfo(key), value, compress_type=ZIP_STORED)
    return result.getvalue()


if __name__ == "__main__":
    import hashlib
    import sys

    folder = Path(sys.argv[1])
    folder.mkdir(mode=0o700)
    manifest = json.loads((ROOT / "manifest.json").read_text())
    raw = workbook()
    if manifest["xlsx"] != {
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }:
        sys.exit("synthetic workbook differs from reviewed fixture")
    (folder / "mini.xlsx").write_bytes(raw)
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")

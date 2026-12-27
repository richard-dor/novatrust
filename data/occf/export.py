"""Read the public OCCF register, validate it, and check or regenerate its CSV."""
import argparse
import csv
import io
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
FIELDS = "occf_id scope decision basis_id risk_area owner_role review_status".split()
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def read_register(source):
    """Accept the public three-tab template only. Never feed private workbooks here."""
    with ZipFile(source) as book:
        def root(name):
            return ET.fromstring(book.read("xl/" + name))

        sheets = root("workbook.xml").find(NS + "sheets")
        if [s.get("name") for s in sheets] != ["Dashboard", "Register", "Basis"]:
            raise ValueError("Expected the three public tabs in template order")
        strings = []
        if "xl/sharedStrings.xml" in book.namelist():
            strings = ["".join(x.itertext()) for x in root("sharedStrings.xml")]

        def rows(index):
            sheet = root(f"worksheets/sheet{index}.xml")
            for row in sheet.find(NS + "sheetData"):
                record = {}
                for cell in row.findall(NS + "c"):
                    if cell.find(NS + "f") is not None:
                        raise ValueError("No formulas in data tabs")
                    kind = cell.get("t")
                    value = cell.findtext(NS + "v", "")
                    if kind == "inlineStr":
                        value = "".join(cell.find(NS + "is").itertext())
                    elif kind == "s":
                        value = strings[int(value)]
                    if value:
                        if value.lstrip().startswith(("=", "+", "-", "@")):
                            raise ValueError("Unsafe CSV field")
                        record[cell.get("r").rstrip("0123456789")] = value
                if record:
                    yield record

        basis = list(rows(3))
        decisions = {r["A"]: r["B"] for r in basis[1:]}
        if len(decisions) != 26 or len(basis) != 27:
            raise ValueError("Expected 26 distinct bases")
        table = list(rows(2))
        if any(set(r) != set("ABCDEFG") for r in table):
            raise ValueError("Register must have seven populated columns")
        values = [[r[c] for c in "ABCDEFG"] for r in table]
        if values[0] != FIELDS or len(values) != 426:
            raise ValueError("Unexpected register schema or population")
        seen = set()
        for key, scope, decision, basis_id, area, owner, status in values[1:]:
            if key in seen or not re.fullmatch(r"OCCF-[0-9]{4}", key):
                raise ValueError("Duplicate or malformed OCCF ID")
            if decisions.get(basis_id) != decision or decision not in {
                "Mandatory", "Voluntarily adopted", "Risk-driven"
            }:
                raise ValueError("Decision and basis mismatch")
            if status not in {"Pending", "In review", "Reviewed", "Rework"}:
                raise ValueError("Unknown review status")
            seen.add(key)
        if seen != {f"OCCF-{i:04}" for i in range(1, 426)}:
            raise ValueError("Unexpected baseline ID set")
        return sorted(values[1:])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate occf.csv")
    args = parser.parse_args()
    records = read_register(ROOT / "OCCF.xlsx")
    buffer = io.StringIO()
    csv.writer(buffer, lineterminator="\n").writerows([FIELDS, *records])
    payload = buffer.getvalue().encode("utf-8")
    target = ROOT / "occf.csv"
    if args.write:
        target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise SystemExit("CSV differs from the workbook")
    print(f"Verified {len(records)} OCCF decisions")


if __name__ == "__main__":
    main()

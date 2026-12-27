"""Read cached OOXML values only. Match reviewed labels, never column positions."""

import io
import re
import stat
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

from .scf_native import RELEASE, require, text

MAIN = "SCF 2026.4"
SHEETS = {
    MAIN: "controls",
    "Focal Documents (FD)": "authoritative_sources",
    "SCF Domains & Principles": "domains",
    "Evidence Request List 2026.4": "evidence_request_list",
    "Assessment Objectives 2026.4": "assessment_objectives",
    "Change Overview": None,
    "STRM Errata": None,
}
ANNOTATIONS = {
    "legacy_id",
    "compensating_reference",
    "compensating_name",
    "compensating_description",
    "compensating_justification",
    "applicability",
    "risk",
}
MAX_PARTS = 512
MAX_EXPANDED = 192_000_000
MAX_CELLS = 2000000
MAX_TEXT = 128_000_000
MAX_DIAGNOSTICS = 50000
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def xml(book, name):
    if name in ("xl/workbook.xml", "xl/_rels/workbook.xml.rels"):
        require(book.getinfo(name).file_size <= 2_000_000, "metadata_limit")
    raw = book.read(name)
    require(
        b"\x00" not in raw and b"<!DOCTYPE" not in raw and b"<!ENTITY" not in raw,
        "unsafe_xml",
    )
    # Decode explicitly to exclude alternate encodings that could mask declarations.
    return io.StringIO(raw.decode("utf-8-sig"))


def parts(book):
    names = set()
    total = 0
    require(len(book.filelist) <= MAX_PARTS, "part_limit")
    for part in book.infolist():
        name = part.filename
        require(
            name == part.orig_filename
            and name not in names
            and not name.startswith("/")
            and "\\" not in name
            and ".." not in name.split("/")
            and ":" not in name,
            "unsafe_member",
        )
        require(
            not stat.S_ISLNK(part.external_attr >> 16)
            and not part.flag_bits & 1
            and part.compress_type in (ZIP_STORED, ZIP_DEFLATED),
            "unsafe_member",
        )
        total += part.file_size
        require(
            total <= MAX_EXPANDED
            and part.file_size <= max(1, part.compress_size) * 250,
            "expansion_limit",
        )
        names.add(name)
    relationships = {}
    for rel in ET.parse(xml(book, "xl/_rels/workbook.xml.rels")).getroot():
        require(rel.get("Id") not in relationships, "duplicate_relationship")
        if rel.get("TargetMode") != "External":
            relationships[rel.get("Id")] = rel.get("Target", "")
    paths = {}
    for sheet in ET.parse(xml(book, "xl/workbook.xml")).iter(NS + "sheet"):
        name = text(sheet.get("name"))
        target = relationships.get(sheet.get(RID), "").removeprefix("/xl/")
        require("xl/" + target in names, "missing_sheet_part")
        require(
            re.fullmatch(r"worksheets/[A-Za-z0-9_.-]+\.xml", target)
            and name not in paths
            and target not in paths.values(),
            "sheet_relationship",
        )
        paths[name] = target
    require(SHEETS.keys() <= paths.keys(), "missing_sheet")
    return paths


def rich(element):
    return "".join(t.text or "" for t in element.iter(NS + "t"))


def elements(stream, tag):
    depth = 0
    for event, node in ET.iterparse(stream, events=("start", "end")):
        if event == "start":
            depth += 1
            require(depth <= 48, "xml_depth")
        else:
            depth -= 1
            if node.tag == NS + tag:
                yield node
                node.clear()


def value(cell, strings):
    raw = cell.findtext(NS + "v")
    kind = cell.get("t", "n")
    if kind == "inlineStr":
        return rich(cell)
    if kind == "s":
        require(
            raw and raw.isascii() and raw.isdigit() and int(raw) < len(strings),
            "string_index",
        )
        return strings[int(raw)]
    require(kind in ("n", "str", "b", "d", "e"), "cell_type")
    return raw or ""


def read_workbook(raw):
    sheets = {}
    cells = chars = 0
    with ZipFile(io.BytesIO(raw)) as book:
        paths = parts(book)
        strings = []
        if "xl/sharedStrings.xml" in book.namelist():
            for item in elements(xml(book, "xl/sharedStrings.xml"), "si"):
                require(len(strings) < MAX_CELLS, "string_limit")
                strings.append(rich(item))
        for name in SHEETS:
            rows = {}
            for row in elements(xml(book, "xl/" + paths[name]), "row"):
                number = int(row.get("r", "0"))
                require(0 < number <= 1048576 and number not in rows, "row_coordinate")
                record = {}
                for cell in row.iter(NS + "c"):
                    cells += 1
                    require(cells <= MAX_CELLS, "cell_limit")
                    coord = re.fullmatch(
                        r"([A-Z]{1,3})([1-9][0-9]*)", cell.get("r", "")
                    )
                    require(
                        coord and int(coord[2]) == number and coord[1] not in record,
                        "cell_coordinate",
                    )
                    if cell.find(NS + "f") is not None:
                        cached = cell.findtext(NS + "v")
                        if cached is None or cached == "":
                            record[coord[1]] = {
                                "formula_cache": "absent" if cached is None else "empty"
                            }
                            continue
                    content = value(cell, strings)
                    chars += len(content)
                    require(chars <= MAX_TEXT and len(content) <= 131072, "text_limit")
                    # Preserve errors for private inventory without treating them as text.
                    record[coord[1]] = (
                        {"error": content} if cell.get("t") == "e" else content
                    )
                rows[number] = {col: v for col, v in record.items() if v}
            sheets[name] = rows
    return list(paths), sheets


def header(rows, signature):
    require(isinstance(signature, dict) and signature, "signature")
    require(len(signature) <= 128, "signature_limit")
    labels = [text(label) for label in signature.values()]
    required = set(labels)
    require(len(set(labels)) == len(labels), "duplicate_label")
    matches = []
    for number, row in rows.items():
        if required <= {v for v in row.values() if isinstance(v, str)}:
            inverse = {v: k for k, v in row.items() if isinstance(v, str)}
            require(
                all(list(row.values()).count(v) == 1 for v in labels),
                "ambiguous_column",
            )
            matches.append(
                (number, {role: inverse[label] for role, label in signature.items()})
            )
    require(len(matches) == 1, "ambiguous_or_missing_header")
    return matches[0]


def signatures(profile, tables):
    """Validate closed role namespaces before composing the main header."""
    require(
        isinstance(profile, dict)
        and profile.keys()
        == {"release", "release_field", "sheets", "mappings", "annotations"}
        and profile["release"] == RELEASE
        and isinstance(profile["sheets"], dict)
        and profile["sheets"].keys() == SHEETS.keys(),
        "signature_release",
    )
    text(profile["release_field"])
    mappings = profile["mappings"]
    annotations = profile["annotations"]
    require(
        isinstance(mappings, dict)
        and mappings
        and mappings.keys() <= tables["authoritative_sources"].keys(),
        "mapping_columns",
    )
    require(
        isinstance(annotations, dict) and annotations.keys() == ANNOTATIONS,
        "annotation_columns",
    )
    result = profile["sheets"].copy()
    for name, table in SHEETS.items():
        roles = {"id"} if table else {"entry"}
        if name == MAIN:
            roles |= {"title", "description"}
        signature = result[name]
        require(
            isinstance(signature, dict) and signature.keys() == roles, "sheet_roles"
        )
    # Only generated mapping roles can start with map:. Annotation keys are fixed.
    result[MAIN] = {
        **result[MAIN],
        **{"map:" + key: label for key, label in mappings.items()},
        **annotations,
    }
    return result


def check_required_cells(row, columns):
    """Never treat an unresolved value as blank or as mapping membership."""
    for role, col in columns.items():
        if role in ANNOTATIONS:
            continue
        observed = row.get(col, "")
        if isinstance(observed, dict) and "formula_cache" in observed:
            require(False, "missing_formula_cache")
        require(isinstance(observed, str), "reconciliation_cell_error")


def reconcile(workbook, profile, tables, populations):
    names, sheets = workbook
    reviewed = signatures(profile, tables)
    mappings = profile["mappings"]
    annotations = profile["annotations"]
    coverage = {
        src: {"native": len(populations.get(src, ())), "workbook": 0}
        for src in mappings
    }
    issues = []
    extra = []
    headers = {}
    metrics = {
        "sheets": len(names),
        "mapping_columns": len(mappings),
        "ids": 0,
        "titles": 0,
        "descriptions": 0,
    }

    def issue(category, sheet, coord, expected, observed):
        require(len(issues) < MAX_DIAGNOSTICS, "diagnostic_limit")
        issues.append(
            {
                "category": category,
                "sheet": sheet,
                "coordinate": coord,
                "expected": expected,
                "observed": observed,
            }
        )

    for name, table in SHEETS.items():
        signature = reviewed[name]
        number, columns = header(sheets[name], signature)
        headers[name] = {
            "row": number,
            "columns": columns,
            "labels": signature,
            "coordinates": {role: f"{col}{number}" for role, col in columns.items()},
        }
        seen = set()
        for n, row in sheets[name].items():
            if n <= number or not row:
                continue
            if not table:
                extra.append({"sheet": name, "row": n, "unresolved": row})
                continue
            check_required_cells(row, columns)
            key = row.get(columns["id"])
            if not key:
                issue("missing_row_id", name, columns["id"] + str(n), None, None)
                continue
            require(key not in seen, "duplicate_workbook_id")
            seen.add(key)
            if key not in tables[table]:
                issue("extra_id", name, columns["id"] + str(n), None, key)
                continue
            if name != MAIN:
                continue
            metrics["ids"] += 1
            for role, field in (
                ("title", "scf_control_name"),
                ("description", "description"),
            ):
                expected = tables[table][key][field]
                observed = row.get(columns[role])
                if expected == observed:
                    metrics[role + "s"] += 1
                else:
                    issue(role, name, columns[role] + str(n), expected, observed)
            for source in mappings:
                col = columns["map:" + source]
                coverage[source]["workbook"] += int(bool(row.get(col)))
                expected = key in populations.get(source, ())
                if bool(row.get(col)) != expected:
                    issue(
                        "mapping_population", name, col + str(n), expected, row.get(col)
                    )
            for role in annotations:
                col = columns[role]
                if col in row:
                    extra.append(
                        {
                            "control": key,
                            "type": role,
                            "coordinate": col + str(n),
                            "raw": row[col],
                        }
                    )
        if table:
            for key in sorted(tables[table].keys() - seen):
                issue("missing_id", name, None, key, None)
    return {
        "rights": "restricted_local",
        "sheets": names,
        "headers": headers,
        "metrics": metrics,
        "mapping_populations": coverage,
        "discrepancies": issues,
        "annotations": extra,
    }

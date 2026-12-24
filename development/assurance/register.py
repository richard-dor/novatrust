"""Clause register for a closed fictional 2026 solicitation and award format."""

import json
import re
from pathlib import Path

SAMPLE = Path(__file__).with_name("contracts.txt")
RULES = {
    "7012": ("MAY 2024", "204.7304(c)", "(m)", "Protect covered data and report incidents"),
    "7019": ("NOV 2023", "204.7304(d)", "offer only", "Check assessment currency before award"),
    "7020": ("NOV 2023", "204.7304(e)", "(g)", "Support assessments and check covered suppliers"),
    "7021": ("NOV 2025", "204.7504(a)(1)", "(f)", "Verify appropriate CMMC status before award"),
}
CLAUSE = r"DFARS 252\.204-(70[0-9]{2}) \(([A-Z]{3} [0-9]{4})\)"
ORDER = (r"Order (PO-[0-9]{2}) with ([A-Za-z]+) for (services|COTS) involves "
         r"(CDI|CUI|FCI|public) and (ordinary|critical) support\.")


def parse(pattern, line):
    match = re.fullmatch(pattern, line)
    if not match:
        raise ValueError("unsupported contract syntax")
    return match.groups()


def register(text):
    solicitation, award, *orders = text.splitlines()
    documents = {}
    for kind, line in [("Solicitation", solicitation), ("Award", award)]:
        contract, terms = parse(kind + r" ([A-Z0-9-]+) includes (.+)\.", line)
        for term in terms.split(", "):
            code, edition = parse(CLAUSE, term)
            if code not in RULES or RULES[code][0] != edition or code in documents:
                raise ValueError("unknown, repeated or unsupported clause")
            if (code == "7019") != (kind == "Solicitation"):
                raise ValueError("wrong document stage")
            documents[code] = contract
    if len(set(documents.values())) != 2 or len(orders) != 3:
        raise ValueError("expected two source documents and three orders")
    output, ids, suppliers = [], set(), set()
    for line in orders:
        order, supplier, product, data, support = parse(ORDER, line)
        if order in ids or supplier.casefold() in suppliers:
            raise ValueError("duplicate order or supplier")
        ids.add(order)
        suppliers.add(supplier.casefold())
        services = product == "services"
        triggers = {"7012": data == "CDI" or support == "critical",
                    "7019": False, "7020": services,
                    "7021": services and data != "public"}
        for code, (edition, prescription, paragraph, duty) in RULES.items():
            output.append(dict(order=order, supplier=supplier, source=documents.get(code),
                               clause="252.204-" + code, edition=edition,
                               prescription=prescription, paragraph=paragraph,
                               expected=True, present=code in documents,
                               decision="review omission" if code not in documents else
                               "flow" if triggers[code] else "no flow",
                               prime_duty=duty, facts=[product, data, support]))
    return output


if __name__ == "__main__":
    print(json.dumps(register(SAMPLE.read_text()), indent=2))

# Orion Common Control Framework (OCCF)

[Open the workbook](OCCF.xlsx) · [Browse the register](occf.csv) · [Enterprise blueprint](../../docs/scenario/003A-enterprise-blueprint.md)

The public decision register covers 425 fictional Orion Dynamics controls. It records why each item is in scope and who should review it. An ID is a stable join key. Rows may share every attribute except the key. Detailed objectives, licensed references, crosswalks and evidence stay outside this public repository under [AMD-03](../../docs/decisions/BIP-AMD-03-enterprise-simulation-and-assurance-at-scale.md).

## Using the workbook

Open Dashboard for the breakdown by operating scope and decision. Filter Register by owner or decision and look up its basis_id on Basis. Mandatory includes fictional contract commitments and safeguards selected to support legal outcomes. Voluntary decisions are selected internal practices. Risk-driven decisions address operational exposure. The obligations are scenario assumptions. Reviewed means the classification was reviewed. It says nothing about test effectiveness.

## Editing and reading the data

The version of OCCF.xlsx on the default branch after review is authoritative for public decisions. Edit a branch copy in Excel. Keep IDs, sheet order and headers stable. Keep the file free of internal notes, source material, hidden data and personal information. Never substitute the private workbook. Review the binary separately before publication.

From the repository root run:

```sh
python data/occf/export.py --write
python data/occf/export.py
git diff -- data/occf/occf.csv
```

Commit both files together. The check compares the seven fields of Register in ID order with the generated UTF-8 CSV. Read occf.csv with csv.DictReader and join on occf_id. The Python standard library is sufficient. The CSV is a decision inventory, not the executable NovaTrust control contract. This deliverable makes no changes to the existing evaluator, package or release scope.

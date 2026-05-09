#!/usr/bin/env python3
"""Append a paper row to a configurable reference-library index."""

import argparse
import datetime
import json
import sys
from openpyxl import load_workbook

DEFAULT_COLUMNS = {
    "file_name": "file_name",
    "title": "paper_title",
    "directory": "directory",
    "journal": "journal/conf",
    "year": "year",
    "wiki": "wiki",
    "source": "source",
    "status": "status",
    "date_added": "date_added",
}


def load_config(path):
    if not path:
        return {}
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        print(f"ERROR: config not found: {path}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON config {path}: {exc}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Append a paper to a reference-library .xlsx index")
    parser.add_argument("--config", help="Path to reference-library.config.json")
    parser.add_argument("--xlsx", help="Path to the .xlsx index; overrides config index.path")
    parser.add_argument("--sheet", help="Worksheet name; overrides config index.sheet")
    parser.add_argument("--file_name", required=True, help="PDF filename (e.g. 2025-AiCE-CELL.pdf)")
    parser.add_argument("--title", required=True, help="Full paper title")
    parser.add_argument("--directory", required=True, help="Reference-library subdirectory name")
    parser.add_argument("--journal", default="", help="Journal/conf abbreviation")
    parser.add_argument("--year", type=int, required=True, help="Publication year")
    parser.add_argument("--wiki", choices=["Y", "N", ""], default="", help="In wiki? Y/N")
    parser.add_argument("--source", default="", help="Source/reading-list tag (optional)")
    parser.add_argument("--status", default="", help="Status flag (optional)")
    parser.add_argument(
        "--date_added",
        default=datetime.date.today().isoformat(),
        help="Date added to library, YYYY-MM-DD (default: today)",
    )
    args = parser.parse_args()

    config = load_config(args.config)
    index_config = config.get("index", {})
    xlsx_path = args.xlsx or index_config.get("path")
    sheet_name = args.sheet or index_config.get("sheet")
    columns = {**DEFAULT_COLUMNS, **index_config.get("columns", {})}

    if not xlsx_path:
        print("ERROR: provide --xlsx or config index.path", file=sys.stderr)
        sys.exit(1)

    wb = load_workbook(xlsx_path)
    if sheet_name:
        if sheet_name not in wb.sheetnames:
            print(f"ERROR: worksheet not found: {sheet_name}", file=sys.stderr)
            sys.exit(1)
        ws = wb[sheet_name]
    else:
        ws = wb.active

    headers = {
        str(ws.cell(1, c).value).strip(): c
        for c in range(1, ws.max_column + 1)
        if ws.cell(1, c).value is not None
    }
    required_keys = {"file_name", "title", "directory", "journal", "year", "wiki"}
    missing = {columns[key] for key in required_keys if columns[key] not in headers}
    if missing:
        print(f"ERROR: missing columns in xlsx: {sorted(missing)}", file=sys.stderr)
        sys.exit(1)

    next_row = ws.max_row + 1
    values = {
        "file_name": args.file_name,
        "title": args.title,
        "directory": args.directory,
        "journal": args.journal or None,
        "year": args.year,
        "wiki": args.wiki or None,
        "source": args.source or None,
        "status": args.status or None,
        "date_added": args.date_added,
    }

    for key, value in values.items():
        column_name = columns.get(key)
        if column_name in headers and value is not None:
            ws.cell(next_row, headers[column_name]).value = value

    wb.save(xlsx_path)
    print(f"Added row {next_row}: {args.file_name}")


if __name__ == "__main__":
    main()

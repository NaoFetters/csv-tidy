#!/usr/bin/env python3
"""csv-tidy: a tiny dependency-free CLI to clean and normalize CSV files.

What it does:
  * trims whitespace around every cell
  * normalizes column headers (lowercase, underscores, unique names)
  * drops completely empty rows
  * optionally removes duplicate rows
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path


def clean_header(fieldnames: list[str]) -> list[str]:
    """Normalize header names and make them unique."""
    cleaned: list[str] = []
    seen: dict[str, int] = {}
    for index, name in enumerate(fieldnames, start=1):
        value = (name or "").strip().lower().replace(" ", "_")
        if not value:
            value = f"column_{index}"
        count = seen.get(value, 0) + 1
        seen[value] = count
        cleaned.append(value if count == 1 else f"{value}_{count}")
    return cleaned


def clean_rows(rows: list[list[str]], dedupe: bool = False) -> list[list[str]]:
    """Trim every cell, drop empty rows and optionally drop duplicates."""
    cleaned: list[list[str]] = []
    seen: set[tuple[str, ...]] = set()
    for row in rows:
        values = [cell.strip() for cell in row]
        if not any(values):
            continue
        key = tuple(values)
        if dedupe and key in seen:
            continue
        seen.add(key)
        cleaned.append(values)
    return cleaned


def clean_csv(source: str, output: str | None = None, dedupe: bool = False) -> int:
    """Clean a CSV file and return the number of data rows written."""
    with Path(source).open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.reader(handle))
    if not rows:
        raise ValueError("input file is empty")

    header = clean_header(rows[0])
    body = clean_rows(rows[1:], dedupe=dedupe)

    if output in (None, "-"):
        writer = csv.writer(sys.stdout)
        writer.writerow(header)
        writer.writerows(body)
    else:
        with Path(output).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(header)
            writer.writerows(body)
    return len(body)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Clean and normalize a CSV file.")
    parser.add_argument("source", help="path to the input CSV file")
    parser.add_argument(
        "-o", "--output", help="path to the output CSV file (default: stdout)"
    )
    parser.add_argument("--dedupe", action="store_true", help="remove duplicate rows")
    args = parser.parse_args(argv)

    rows = clean_csv(args.source, args.output, dedupe=args.dedupe)
    if args.output not in (None, "-"):
        print(f"Wrote {rows} rows to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

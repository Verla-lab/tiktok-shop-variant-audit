"""Audit a normalized TikTok Shop variant export, without modifying the input."""

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path


def audit(stream):
    reader = csv.DictReader(stream, strict=True)
    if reader.fieldnames != ["product_id", "variant_id", "sku", "stock"]:
        raise ValueError("expected product_id,variant_id,sku,stock")
    data = []
    seen = set()
    for n, row in enumerate(reader, 2):
        if None in row or None in row.values():
            raise ValueError(f"row {n}: wrong column count")
        for field in ("product_id", "variant_id", "sku"):
            value = row[field]
            if value and not re.fullmatch("[a-zA-Z0-9][a-zA-Z0-9._-]{0,63}", value):
                raise ValueError(f"row {n}: invalid {field}")
        pair = (row["product_id"], row["variant_id"])
        if not all(pair) or pair in seen:
            raise ValueError(f"row {n}: missing or repeated variant identity")
        seen.add(pair)
        data.append(row)
    if not data:
        raise ValueError("no variants")
    counts = Counter(r["sku"] for r in data if r["sku"])
    report = []
    for r in sorted(data, key=lambda r: (r["product_id"], r["variant_id"])):
        flags = []
        if not r["sku"]:
            flags.append("missing_sku")
        elif counts[r["sku"]] > 1:
            flags.append("shared_sku")
        raw = r["stock"]
        if not re.fullmatch("[0-9]{1,9}", raw):
            flags.append("invalid_stock" if raw else "missing_stock")
            units = None
        else:
            units = int(raw)
        status = "review" if flags else "sold_out" if units == 0 else "in_stock"
        report.append({**r, "stock": units, "status": status, "issues": flags})
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    args = parser.parse_args()
    try:
        with args.input.open(encoding="utf-8-sig", newline="") as f:
            result = audit(f)
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        out = csv.DictWriter(
            sys.stdout, fieldnames=list(result[0]), lineterminator="\n"
        )
        out.writeheader()
        for row in result:
            out.writerow({**row, "issues": "|".join(row["issues"])})


if __name__ == "__main__":
    main()

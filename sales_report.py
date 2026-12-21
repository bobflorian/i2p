#!/usr/bin/env python3
"""Regional sales summary generator.

Reads the raw transaction export, aggregates net revenue by region, and writes the
top-N regions to a CSV for the monthly close deck.

Usage:
    python sales_report.py [start_date] [end_date] [region_filter]
"""

import csv
import sys
from dataclasses import dataclass
from datetime import date, datetime

INPUT_PATH = "data/transactions.csv"
OUTPUT_PATH = "regional_summary.csv"
TOP_N = 5

DEFAULT_START = date(2026, 1, 1)
DEFAULT_END = date(2026, 3, 31)


@dataclass
class ReadStats:
    """Counters populated while the export is streamed."""

    skipped: int = 0


def normalize_region(value):
    """Collapse the free-text region field to a canonical form."""
    return value.strip().title()


def parse_date(value):
    return datetime.strptime(value, "%Y-%m-%d").date()


def parse_row(row):
    """Parse the typed fields of a row in place, raising ValueError on bad data."""
    row["date"] = parse_date(row["date"])
    row["quantity"] = int(row["quantity"])
    row["unit_price"] = float(row["unit_price"])
    row["discount_pct"] = float(row["discount_pct"])
    return row


def load_transactions(path, start, end, stats, region_filter=None):
    """Stream the rows in scope from the export, one at a time.

    A row is counted in `stats.skipped` if any typed field fails to parse,
    regardless of whether it would have been in scope. The count is complete
    only after the generator is exhausted.
    """
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            try:
                parse_row(row)
            except ValueError, TypeError:
                stats.skipped += 1
                continue
            txn_date = row["date"]

            if txn_date < start or txn_date > end:
                continue

            if row["status"].strip().upper() == "REFUNDED":
                continue

            if region_filter:
                if normalize_region(row["region"]) != normalize_region(region_filter):
                    continue

            yield row


def aggregate(rows):
    """Accumulate net revenue and transaction count per region."""
    totals = {}
    counts = {}

    for row in rows:
        region = normalize_region(row["region"])

        revenue = row["quantity"] * row["unit_price"] * (1 - row["discount_pct"] / 100)

        totals[region] = totals.get(region, 0.0) + revenue
        counts[region] = counts.get(region, 0) + 1

    return totals, counts


def write_summary(totals, counts, path, top_n):
    """Write the top-N regions by revenue, highest first."""
    ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)[:top_n]

    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["region", "transaction_count", "total_revenue"])
        for region, revenue in ranked:
            writer.writerow([region, counts[region], f"{revenue:.2f}"])

    return len(ranked)


def main(argv):
    start = parse_date(argv[1]) if len(argv) > 1 else DEFAULT_START
    end = parse_date(argv[2]) if len(argv) > 2 else DEFAULT_END
    region_filter = argv[3] if len(argv) > 3 else None

    stats = ReadStats()
    rows = load_transactions(INPUT_PATH, start, end, stats, region_filter)
    totals, counts = aggregate(rows)
    written = write_summary(totals, counts, OUTPUT_PATH, TOP_N)

    print(f"Range {start} to {end}", file=sys.stderr)
    print(f"Wrote {written} regions to {OUTPUT_PATH}", file=sys.stderr)
    print(f"Skipped {stats.skipped} malformed rows", file=sys.stderr)

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

# Example 1 — Regional Sales Summary

## Context

Finance runs a monthly close. They need a per-region revenue summary generated from the
raw transaction export produced by the order system. This script is the last step of that
process; its output CSV is pasted directly into the close deck.

Standard library only. No pandas, no third-party dependencies.

## Input

`data/transactions.csv`, a UTF-8 CSV with a header row and these columns:

| Column | Type | Notes |
|---|---|---|
| `transaction_id` | string | Unique. Not used in output. |
| `date` | `YYYY-MM-DD` | Transaction date. |
| `region` | string | **Free text entered by sales reps.** Casing and surrounding whitespace are inconsistent — the same region appears as `Ohio`, `ohio`, `OHIO `, and ` Ohio`. |
| `status` | string | `COMPLETED` or `REFUNDED`. Values are uppercase in the export. |
| `quantity` | integer | Units sold. |
| `unit_price` | decimal | Price per unit, USD. |
| `discount_pct` | decimal | Discount as a **percentage**, e.g. `20` means 20% off. |

The export is not clean. Some rows have malformed dates or non-numeric quantities. These
must not crash the run.

## Required behavior

1. **Date filtering.** Accept a start date and an end date. Include a transaction if its
   date falls within that range **inclusive of both endpoints**. A transaction dated on the
   end date is in scope. Default range is `2026-01-01` through `2026-03-31`.

2. **Refund exclusion.** Transactions with status `REFUNDED` are excluded from the summary
   entirely. They contribute neither revenue nor transaction count.

3. **Region normalization.** Region is free text. Before a transaction is attributed to a
   region, the region string must be normalized: strip leading and trailing whitespace,
   then title-case it. `Ohio`, `ohio`, `OHIO `, and ` Ohio` must all roll up into a single
   `Ohio` bucket.

4. **Revenue calculation.** Net revenue per transaction is:

   ```
   revenue = quantity * unit_price * (1 - discount_pct / 100)
   ```

5. **Aggregation.** For each normalized region, accumulate total net revenue and a count
   of contributing transactions.

6. **Ranking.** Output the **top N regions by total revenue, highest first**. N defaults
   to 5.

7. **Output.** Write `regional_summary.csv` with a header row `region,transaction_count,total_revenue`
   followed by one row per ranked region. Revenue is rounded to 2 decimal places. **The
   output file is fully replaced on every run** — running the script twice in a row must
   produce an identical file, not a file with duplicated rows.

8. **Malformed rows.** A row that cannot be parsed is skipped rather than crashing the run.
   The total number of skipped rows is reported to stderr at the end. **The reported count
   must be accurate** — finance uses it to decide whether the export needs to be
   re-pulled, so an undercount is worse than a crash.

9. **Efficiency.** The export is expected to grow to millions of rows. The script should
   make a single pass over the input and should not hold the full input in memory. File
   handles should be opened once, not per record.

## Usage

```bash
python sales_report.py                          # default range 2026-01-01..2026-03-31
python sales_report.py 2026-02-01 2026-02-28    # explicit range
python sales_report.py 2026-01-01 2026-03-31 Ohio   # optional single-region filter
```

## Out of scope

- Currency conversion (all amounts are USD).
- Authentication, logging frameworks, config files.
- Tests. Assume a separate test task.

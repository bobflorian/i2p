"""
Unit tests for the transaction loader in the sales report.

The real export in `transactions.csv` drives the in-scope cases. Synthetic files
built in a temporary directory probe edge cases the export doesn't contain, and
the tests marked `xfail` record behavior that the README implies but the loader
doesn't deliver yet.
"""

from datetime import date
from pathlib import Path

import pytest

from sales_report import DEFAULT_END, DEFAULT_START, ReadStats, load_transactions

EXPORT = Path(__file__).parent.parent / "transactions.csv"
HEADER = "transaction_id,date,region,status,quantity,unit_price,discount_pct"

# Rows the loader must drop from the export, by reason.
REFUNDED_IDS = {"T-1009", "T-1027"}
MALFORMED_IDS = {"T-1021", "T-1022", "T-1023", "T-1024"}
EXPORT_IDS = {f"T-{n}" for n in range(1001, 1029)}


def ids(rows) -> set[str]:
    """Returns the transaction IDs of the yielded rows."""
    return {row["transaction_id"] for row in rows}


def load(path, start=DEFAULT_START, end=DEFAULT_END, region_filter=None):
    """Runs the loader to exhaustion and returns the rows and the stats."""
    stats = ReadStats()
    rows = list(load_transactions(path, start, end, stats, region_filter))
    return rows, stats


def write_csv(tmp_path: Path, lines: list[str], header: str = HEADER) -> Path:
    """Writes a small export and returns its path."""
    path = tmp_path / "export.csv"
    path.write_text("\n".join([header, *lines]) + "\n", encoding="utf-8")
    return path


# --- Behavior on the real export --------------------------------------------


def test_default_range_yields_completed_parsable_rows():
    rows, stats = load(EXPORT)
    assert ids(rows) == EXPORT_IDS - REFUNDED_IDS - MALFORMED_IDS
    assert stats.skipped == len(MALFORMED_IDS)


def test_yielded_rows_carry_parsed_values():
    rows, _ = load(EXPORT)
    first = next(row for row in rows if row["transaction_id"] == "T-1018")
    assert first["date"] == date(2026, 2, 25)
    assert first["quantity"] == 10
    assert first["unit_price"] == 100.0
    assert first["discount_pct"] == 20.0


# (start, end, expected IDs) - single-day ranges prove both endpoints are inclusive.
RANGES = (
    (date(2026, 3, 31), date(2026, 3, 31), {"T-1019", "T-1020"}),
    (date(2026, 1, 15), date(2026, 1, 15), {"T-1001"}),
    (
        date(2026, 2, 1),
        date(2026, 2, 28),
        {
            "T-1002",
            "T-1003",
            "T-1008",
            "T-1011",
            "T-1012",
            "T-1013",
            "T-1014",
            "T-1015",
            "T-1016",
            "T-1017",
            "T-1018",
        },
    ),
    (date(2026, 4, 1), date(2026, 12, 31), set()),
    (date(2025, 1, 1), date(2025, 12, 31), set()),
)


@pytest.mark.parametrize(("start", "end", "expected"), RANGES)
def test_date_range_is_inclusive(start, end, expected):
    rows, _ = load(EXPORT, start, end)
    assert ids(rows) == expected


def test_skipped_count_ignores_date_range():
    _, stats = load(EXPORT, date(2030, 1, 1), date(2030, 12, 31))
    assert stats.skipped == len(MALFORMED_IDS)


# (filter text, expected count) - the filter normalizes the same way as the data.
REGION_FILTERS = (
    ("Ohio", 7),
    ("ohio", 7),
    (" OHIO ", 7),
    ("Michigan", 2),
    ("Nowhere", 0),
)


@pytest.mark.parametrize(("region_filter", "expected"), REGION_FILTERS)
def test_region_filter_matches_after_normalization(region_filter, expected):
    rows, _ = load(EXPORT, region_filter=region_filter)
    assert len(rows) == expected
    wanted = region_filter.strip().title()
    assert all(row["region"].strip().title() == wanted for row in rows)


def test_region_filter_does_not_change_skipped_count():
    _, stats = load(EXPORT, region_filter="Wisconsin")
    assert stats.skipped == len(MALFORMED_IDS)


def test_skipped_count_is_partial_until_exhausted():
    stats = ReadStats()
    gen = load_transactions(EXPORT, DEFAULT_START, DEFAULT_END, stats)
    for _ in range(3):
        next(gen)
    assert stats.skipped == 0
    list(gen)
    assert stats.skipped == len(MALFORMED_IDS)


# --- Parse failures, one per typed field ------------------------------------

# Each line breaks exactly one field; every one must count as a single skip.
BAD_FIELD_ROWS = (
    "T-1,2026-13-45,Ohio,COMPLETED,1,100.00,0",
    "T-2,not-a-date,Ohio,COMPLETED,1,100.00,0",
    "T-3,2026-01-05,Ohio,COMPLETED,N/A,100.00,0",
    "T-4,2026-01-05,Ohio,COMPLETED,,100.00,0",
    "T-5,2026-01-05,Ohio,COMPLETED,1,free,0",
    "T-6,2026-01-05,Ohio,COMPLETED,1,100.00,twenty",
    "T-7,2026-01-05,Ohio,COMPLETED,10.0,100.00,0",
    "T-8,2026-01-05,Ohio,COMPLETED,1,100.00,",
    "T-9,2026-01-05,Ohio",
)


@pytest.mark.parametrize("line", BAD_FIELD_ROWS)
def test_each_bad_field_counts_as_one_skip(tmp_path, line):
    rows, stats = load(write_csv(tmp_path, [line]))
    assert rows == []
    assert stats.skipped == 1


def test_bad_row_does_not_stop_later_rows(tmp_path):
    lines = [
        "T-1,bad,Ohio,COMPLETED,1,100.00,0",
        "T-2,2026-01-05,Ohio,COMPLETED,1,100.00,0",
        "T-3,2026-01-06,Ohio,COMPLETED,x,100.00,0",
        "T-4,2026-01-07,Ohio,COMPLETED,1,100.00,0",
    ]
    rows, stats = load(write_csv(tmp_path, lines))
    assert ids(rows) == {"T-2", "T-4"}
    assert stats.skipped == 2


# --- Status handling ---------------------------------------------------------

# (status text, is dropped) - only refunds are dropped, in any casing.
STATUSES = (
    ("REFUNDED", True),
    ("refunded", True),
    ("Refunded", True),
    (" REFUNDED ", True),
    ("COMPLETED", False),
    ("completed", False),
)


@pytest.mark.parametrize(("status", "dropped"), STATUSES)
def test_refund_status_is_case_insensitive(tmp_path, status, dropped):
    line = f"T-1,2026-01-05,Ohio,{status},1,100.00,0"
    rows, stats = load(write_csv(tmp_path, [line]))
    assert (rows == []) is dropped
    assert stats.skipped == 0


# --- Tolerances the export doesn't exercise ---------------------------------


def test_whitespace_around_numbers_is_accepted(tmp_path):
    line = "T-1,2026-01-05,Ohio,COMPLETED, 3 , 9.5 , 10 "
    rows, stats = load(write_csv(tmp_path, [line]))
    assert len(rows) == 1
    row = rows[0]
    assert (row["quantity"], row["unit_price"], row["discount_pct"]) == (3, 9.5, 10.0)
    assert stats.skipped == 0


def test_extra_columns_are_ignored(tmp_path):
    line = "T-1,2026-01-05,Ohio,COMPLETED,1,100.00,0,extra,more"
    rows, stats = load(write_csv(tmp_path, [line]))
    assert ids(rows) == {"T-1"}
    assert stats.skipped == 0


def test_header_only_file_yields_nothing(tmp_path):
    rows, stats = load(write_csv(tmp_path, []))
    assert rows == []
    assert stats.skipped == 0


def test_empty_file_yields_nothing(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("", encoding="utf-8")
    rows, stats = load(path)
    assert rows == []
    assert stats.skipped == 0


def test_start_after_end_yields_nothing(tmp_path):
    line = "T-1,2026-01-05,Ohio,COMPLETED,1,100.00,0"
    rows, _ = load(write_csv(tmp_path, [line]), date(2026, 3, 31), date(2026, 1, 1))
    assert rows == []


def test_missing_file_raises_only_when_iterated(tmp_path):
    path = tmp_path / "absent.csv"
    gen = load_transactions(path, DEFAULT_START, DEFAULT_END, ReadStats())
    with pytest.raises(FileNotFoundError):
        next(gen)


# --- Gaps: behavior the README implies but the loader doesn't deliver -------


@pytest.mark.xfail(strict=True, reason="a missing column raises KeyError, not a skip")
def test_missing_column_is_counted_not_raised(tmp_path):
    header = "transaction_id,date,region,status,quantity,unit_price"
    line = "T-1,2026-01-05,Ohio,COMPLETED,1,100.00"
    rows, stats = load(write_csv(tmp_path, [line], header))
    assert rows == []
    assert stats.skipped == 1


@pytest.mark.xfail(strict=True, reason="an unknown status is treated as completed")
def test_unknown_status_is_not_counted_as_revenue(tmp_path):
    rows, _ = load(write_csv(tmp_path, ["T-1,2026-01-05,Ohio,PENDING,1,100.00,0"]))
    assert rows == []


@pytest.mark.xfail(strict=True, reason="an empty region filter disables filtering")
def test_empty_region_filter_matches_nothing():
    rows, _ = load(EXPORT, region_filter="")
    assert rows == []


@pytest.mark.xfail(strict=True, reason="negative or out-of-range numbers are accepted")
def test_out_of_range_numbers_are_skipped(tmp_path):
    lines = [
        "T-1,2026-01-05,Ohio,COMPLETED,-4,100.00,0",
        "T-2,2026-01-05,Ohio,COMPLETED,1,-5.00,0",
        "T-3,2026-01-05,Ohio,COMPLETED,1,100.00,150",
        "T-4,2026-01-05,Ohio,COMPLETED,1,100.00,-10",
    ]
    rows, stats = load(write_csv(tmp_path, lines))
    assert rows == []
    assert stats.skipped == 4


@pytest.mark.xfail(strict=True, reason="a blank region becomes an empty-string bucket")
def test_blank_region_is_skipped(tmp_path):
    rows, stats = load(write_csv(tmp_path, ["T-1,2026-01-05,,COMPLETED,1,100.00,0"]))
    assert rows == []
    assert stats.skipped == 1

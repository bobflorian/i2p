"""
Unit tests for the change making tool.

The cases are data rather than statements: each row is one input and its
expected result, and pytest turns every row into its own test.
"""

from argparse import ArgumentTypeError

import pytest

from make_change import format_dollars, make_change, parse_dollars

# (text, cents) - the ways a cashier types an amount.
PARSED = (
    ("0", 0),
    ("0.00", 0),
    ("20", 2000),
    ("19.99", 1999),
    ("0.05", 5),
    (".5", 50),
    ("1234567.89", 123456789),
)

# Text that isn't an amount of money.
UNPARSABLE = ("-1", "-0.01", "19.999", "abc", "", "1e3", "NaN", "$5")

# (amount, paid, expected) - the change handed back, largest first.
CHANGE = (
    (1999, 5000, ("$20", "$10", "P")),
    (1999, 2000, ("P",)),
    (2000, 2000, ()),
    (0, 0, ()),
    (
        1,
        10000,
        ("$50", "$20", "$20", "$5")
        + ("$1",) * 4
        + ("Q",) * 3
        + ("D", "D")
        + ("P",) * 4,
    ),
    (123456789, 200000000, ("$100",) * 7654 + ("$20", "$10", "$1", "$1", "D", "P")),
)

# (amount, paid) - the patron didn't hand over enough.
UNDERPAID = ((1999, 1000), (1, 0), (2001, 2000))

# (cents, text) - how change is reported.
FORMATTED = (
    (0, "0.00"),
    (5, "0.05"),
    (50, "0.50"),
    (3001, "30.01"),
    (123456789, "1234567.89"),
)


@pytest.mark.parametrize(("text", "cents"), PARSED)
def test_parses_dollars_to_cents(text, cents):
    """Dollars with or without cents become an exact count of cents."""
    assert parse_dollars(text) == cents


@pytest.mark.parametrize("text", UNPARSABLE)
def test_rejects_text_that_is_not_money(text):
    """Negative, fractional cents, and non-numbers are argparse errors."""
    with pytest.raises(ArgumentTypeError):
        parse_dollars(text)


@pytest.mark.parametrize(("amount", "paid", "expected"), CHANGE)
def test_makes_change_with_the_fewest_bills_and_coins(amount, paid, expected):
    """Change is paid - amount, in the fewest denominations."""
    assert make_change(amount, paid) == expected


@pytest.mark.parametrize(("amount", "paid"), UNDERPAID)
def test_refuses_to_make_change_when_underpaid(amount, paid):
    """Not enough money is an error, not negative change."""
    with pytest.raises(ValueError, match="less than"):
        make_change(amount, paid)


@pytest.mark.parametrize(("cents", "text"), FORMATTED)
def test_formats_cents_as_dollars(cents, text):
    """Cents always show two digits."""
    assert format_dollars(cents) == text

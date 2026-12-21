"""
Unit tests for the shared coin module.

The cases are data rather than statements: each row is one (taken, expected)
pair, and pytest turns every row into its own test.
"""

import pytest

from coins import BILLS, COINS, DENOMINATIONS, render_counts
from main_coin_challenge_greedy import take_coins

# (taken, expected) - the coins as either solution hands them back, and the
# count of each denomination as the CLI prints it.
COUNTS = (
    ((), ""),
    (("P",), "1P"),
    (("N",), "1N"),
    (("Q", "N"), "1Q 1N"),
    (("Q", "D", "N", "P"), "1Q 1D 1N 1P"),
    (("Q", "Q", "Q", "D", "D", "P", "P", "P", "P"), "3Q 2D 4P"),
    (("Q",) * 20, "20Q"),
    # Any symbols work, so an arbitrary coin set renders the same way.
    (("B", "B", "A"), "2B 1A"),
)


@pytest.mark.parametrize(("taken", "expected"), COUNTS)
def test_counts_each_denomination(taken, expected):
    """Each denomination appears once, with its count, in the order taken."""
    assert render_counts(taken) == expected


def test_omits_denominations_not_taken():
    """A coin that isn't in the answer doesn't appear as a zero."""
    assert "D" not in render_counts(("Q", "N"))
    assert "0" not in render_counts(("Q", "N"))


def test_bills_are_the_common_us_bills_largest_first():
    """Six bills, valued in cents, ordered so greedy can take them in turn."""
    assert BILLS == (
        ("$100", 10000),
        ("$50", 5000),
        ("$20", 2000),
        ("$10", 1000),
        ("$5", 500),
        ("$1", 100),
    )


def test_denominations_are_bills_then_coins():
    """The full set for change making is every bill followed by every coin."""
    assert DENOMINATIONS == BILLS + COINS


def test_greedy_takes_bills_before_coins():
    """$30.01 is a twenty, a ten, and a penny."""
    assert take_coins(3001, DENOMINATIONS) == ("$20", "$10", "P")

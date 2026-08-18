"""
Unit tests for the dynamic programming implementation of the coin challenge.

The cases are data rather than statements: each row is one
(coins, amount, expected) triple that pytest expands into its own test, so a
failing coin set names itself instead of hiding behind the assert above it.
"""

import pytest

from coins import COINS
from main_coin_challenge_dp import change_table, coin_table, represent_coins
from main_coin_challenge_greedy import represent_coins as greedy_represent_coins

QUARTER_DIME_PENNY = (("Q", 25), ("D", 10), ("P", 1))
THREES_AND_FOURS = (("A", 3), ("B", 4))
NICKELS_ONLY = (("N", 5),)
DIMES_AND_NICKELS = (("D", 10), ("N", 5))

# (coins, amount, expected) - None where the coin set cannot reach the amount.
CASES = (
    # The examples from the problem statement.
    (COINS, 1, "P"),
    (COINS, 2, "PP"),
    (COINS, 4, "PPPP"),
    (COINS, 5, "N"),
    # Combinations.
    (COINS, 6, "NP"),
    (COINS, 16, "DNP"),
    (COINS, 30, "QN"),
    (COINS, 41, "QDNP"),
    (COINS, 99, "QQQDDPPPP"),
    # Without the nickel the greedy answer is wrong: 30 is DDD, not QPPPPP.
    (QUARTER_DIME_PENNY, 1, "P"),
    (QUARTER_DIME_PENNY, 25, "Q"),
    (QUARTER_DIME_PENNY, 26, "QP"),
    (QUARTER_DIME_PENNY, 30, "DDD"),
    (QUARTER_DIME_PENNY, 40, "DDDD"),
    (QUARTER_DIME_PENNY, 41, "DDDDP"),
    # An arbitrary coin set with no penny-like coin still finds the minimum.
    (THREES_AND_FOURS, 3, "A"),
    (THREES_AND_FOURS, 7, "BA"),
    (THREES_AND_FOURS, 8, "BB"),
    (THREES_AND_FOURS, 9, "AAA"),
    (THREES_AND_FOURS, 12, "BBB"),
    # A coin set of one only reaches multiples of that coin.
    (NICKELS_ONLY, 5, "N"),
    (NICKELS_ONLY, 10, "NN"),
    (NICKELS_ONLY, 15, "NNN"),
    # Amounts that cannot be built from the coin set are None.
    (DIMES_AND_NICKELS, 3, None),
    (DIMES_AND_NICKELS, 7, None),
    (DIMES_AND_NICKELS, 15, "DN"),
    (DIMES_AND_NICKELS, 23, None),
)

# (coins, amount, expected) - the coins themselves, before rendering.
SHAPES = (
    (COINS, 0, ()),
    (COINS, 41, ("Q", "D", "N", "P")),
    (COINS, 99, ("Q", "Q", "Q", "D", "D", "P", "P", "P", "P")),
    (DIMES_AND_NICKELS, 3, None),
)


@pytest.mark.parametrize(("coins", "amount", "expected"), CASES)
def test_finds_the_fewest_coins(coins, amount, expected):
    """Every amount is solved optimally, for any coin set."""
    assert represent_coins(amount, coins) == expected


@pytest.mark.parametrize(("coins", "amount", "expected"), SHAPES)
def test_reports_the_coins_themselves(coins, amount, expected):
    """The coins are the answer; the string is only how they are displayed."""
    assert coin_table(amount, coins)[amount] == expected


@pytest.mark.parametrize("amount", (-1, 1001))
@pytest.mark.parametrize("solve", (coin_table, change_table, represent_coins))
def test_rejects_amounts_outside_the_supported_range(solve, amount):
    """A negative target scans nothing, and the empty table that falls out of
    that would answer "" -- payable with no coins -- for a debt."""
    with pytest.raises(ValueError, match="between 0 and 1000"):
        solve(amount)


def test_zero_amount():
    """Edge case checking if zero returns an empty representation."""
    assert change_table(0) == ("",)
    assert change_table(10)[0] == ""


def test_table_covers_every_amount():
    """The table holds one entry per amount from zero to the target."""
    assert len(change_table(10)) == 11


def test_table_agrees_with_single_amount_lookups():
    """Building the table once gives what asking one amount at a time gives."""
    assert change_table(60) == tuple(represent_coins(amount) for amount in range(61))


def test_matches_greedy_on_the_canonical_coin_set():
    """USD coins are canonical, so the greedy answer is already optimal.

    Where the two disagree it is the coin set that is at fault, not the
    algorithms see the no-nickel cases above.
    """
    assert change_table(100) == tuple(
        greedy_represent_coins(amount) for amount in range(101)
    )

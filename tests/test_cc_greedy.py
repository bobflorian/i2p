"""
Unit tests for the greedy implementation of the coin challenge.

The cases are data rather than statements: each row is one (input, expected)
pair, and pytest turns every row into its own test.  A failure then names
the case that broke instead of stopping at the first assert of a long run.
"""

import pytest

from coins import COINS
from main_coin_challenge_greedy import represent_coins, take_coins

# (amount, expected) -- the examples from the problem statement, then
# combinations, then the edges of the range the CLI accepts.
AMOUNTS = (
    (0, ""),
    (1, "P"),
    (2, "PP"),
    (3, "PPP"),
    (4, "PPPP"),
    (5, "N"),
    (6, "NP"),
    (16, "DNP"),
    (30, "QN"),
    (41, "QDNP"),
    (99, "QQQDDPPPP"),
    (100, "QQQQ"),
    (1000, "Q" * 40),
)

# (amount, coins, expected) - the coin set is an argument, not a global.
COIN_SETS = (
    (30, (("D", 10), ("P", 1)), "DDD"),
    (15, (("D", 10), ("N", 5)), "DN"),
    # Greedy is only optimal for canonical coin sets.  Drop the nickel and it
    # uses six coins where the dp solution uses three (DDD).
    (30, (("Q", 25), ("D", 10), ("P", 1)), "QPPPPP"),
)


@pytest.mark.parametrize(("amount", "expected"), AMOUNTS)
def test_represents_the_amount(amount, expected):
    """Each amount renders as the fewest USD coins that make it."""
    assert represent_coins(amount) == expected


@pytest.mark.parametrize("amount", (-1, 1001))
def test_rejects_amounts_outside_the_supported_range(amount):
    """The bound is enforced in the function, not only at the CLI edge."""
    with pytest.raises(ValueError, match="between 0 and 1000"):
        represent_coins(amount)


# (amount, expected) - the coins themselves, before they become a string.
TAKEN = (
    (0, ()),
    (5, ("N",)),
    (41, ("Q", "D", "N", "P")),
    (99, ("Q", "Q", "Q", "D", "D", "P", "P", "P", "P")),
)


@pytest.mark.parametrize(("amount", "coins", "expected"), COIN_SETS)
def test_honours_the_given_coin_set(amount, coins, expected):
    """A different coin set gives a different answer, optimal or not."""
    assert represent_coins(amount, coins) == expected


@pytest.mark.parametrize(("amount", "expected"), TAKEN)
def test_reports_the_coins_taken(amount, expected):
    """The coins are the answer; the string is only how they are displayed."""
    assert take_coins(amount) == expected


# (amount, coins) greedy strands a remainder it cannot pay.  None here
# means "greedy gave up", not "impossible": the dp module solves 6 and 9.
UNPAYABLE = (
    (7, (("N", 5),)),
    (23, (("N", 5),)),
    (6, (("B", 4), ("A", 3))),
    (9, (("B", 4), ("A", 3))),
)


@pytest.mark.parametrize(("amount", "coins"), UNPAYABLE)
def test_refuses_to_under_pay(amount, coins):
    """A short answer is a wrong answer, so it is reported as None."""
    assert take_coins(amount, coins) is None
    assert represent_coins(amount, coins) is None


@pytest.mark.parametrize(("amount", "expected"), AMOUNTS)
def test_every_answer_is_worth_the_amount(amount, expected):
    """The coins handed back must add up to exactly what was asked for."""
    value = dict(COINS)
    assert sum(value[symbol] for symbol in take_coins(amount)) == amount


def test_sorts_the_coin_set_itself():
    """An unordered coin set is prepared, not silently mispriced."""
    unordered = (("P", 1), ("N", 5), ("Q", 25), ("D", 10))
    assert represent_coins(41, unordered) == "QDNP"
    assert represent_coins(41, unordered) == represent_coins(41)

"""
Coin values must be positive whole numbers of cents.

A zero coin used to crash greedy with ZeroDivisionError, and a negative coin
crashed dynamic programming with IndexError; both solutions now reject a bad
coin set up front with a ValueError that names the offending coin.
"""

import pytest

from coins import COINS, validate_coins
from main_coin_challenge_dp import coin_table
from main_coin_challenge_dp import represent_coins as dp_represent
from main_coin_challenge_greedy import represent_coins as greedy_represent
from main_coin_challenge_greedy import take_coins

# (coins, message) - each set holds one bad coin among good ones.
BAD_COIN_SETS = (
    ((("Q", 25), ("Z", 0)), r"coin 'Z' has value 0"),
    ((("Q", 25), ("M", -5)), r"coin 'M' has value -5"),
    ((("Q", 25), ("H", 2.5)), r"coin 'H' has value 2\.5"),
    ((("Q", 25), ("S", "10")), r"coin 'S' has value '10'"),
    ((("Q", 25), ("B", True)), r"coin 'B' has value True"),
)

SOLVERS = (
    pytest.param(take_coins, id="greedy-take_coins"),
    pytest.param(greedy_represent, id="greedy-represent_coins"),
    pytest.param(coin_table, id="dp-coin_table"),
    pytest.param(dp_represent, id="dp-represent_coins"),
)


@pytest.mark.parametrize("solve", SOLVERS)
@pytest.mark.parametrize(("coins", "message"), BAD_COIN_SETS)
def test_bad_coin_raises_value_error(solve, coins, message):
    """Every entry point rejects a non-positive or non-integer coin clearly."""

    with pytest.raises(ValueError, match=message):
        solve(30, coins)


@pytest.mark.parametrize("solve", SOLVERS)
def test_empty_coin_set_raises_value_error(solve):
    """With no coins at all there is nothing to pay with."""

    with pytest.raises(ValueError, match="at least one coin"):
        solve(30, ())


def test_valid_coins_pass_validation():
    """The standard coin set and any positive integers are accepted."""

    validate_coins(COINS)
    validate_coins((("A", 1), ("B", 7)))

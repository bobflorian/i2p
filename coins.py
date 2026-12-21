"""
The denominations shared by every solution, and the rendering they share.
"""

from collections import Counter

# It was not specifically mentioned that the coin definition is USD,
# but it's implied that Q = quarter, D = dime, N = nickel, P = penny.

COINS = (("Q", 25), ("D", 10), ("N", 5), ("P", 1))

# The bills a register hands out as change, valued in cents so that bills
# and coins share one unit.  The symbol is what the CLI prints.
BILLS = (
    ("$100", 10000),
    ("$50", 5000),
    ("$20", 2000),
    ("$10", 1000),
    ("$5", 500),
    ("$1", 100),
)

# The full set for change making, largest first.
DENOMINATIONS = BILLS + COINS


def render_counts(taken):
    """
    Returns the count of each denomination in `taken`, as "3Q 2D 4P".

    Denominations appear in the order they were first taken, which both
    solutions produce largest first, and a denomination that wasn't taken
    doesn't appear at all. An empty `taken` renders as an empty string.
    """

    return " ".join(f"{count}{symbol}" for symbol, count in Counter(taken).items())


def validate_coins(coins: tuple[tuple[str, int], ...]) -> None:
    """
    Checks that a coin set can be used to make change.

    Args:
        coins: (symbol, value) pairs, with values in cents.

    Raises:
        ValueError: If `coins` is empty, or a value isn't a positive integer.
            A zero coin would never reduce the amount owed, and a negative
            one would grow it.
    """

    if not coins:
        raise ValueError("The coin set must contain at least one coin")

    for symbol, value in coins:
        # bool is a subclass of int, but True isn't a coin.
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError(
                f"Every coin must be a positive whole number of cents: "
                f"coin {symbol!r} has value {value!r}"
            )

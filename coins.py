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

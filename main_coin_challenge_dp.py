"""
Solution for coin change using dynamic programming.

Unlikwe the greedy solution in main_coin_challenge_greedy.py, this finds the
true minimum for any coin set, including the ones where taking the largest
coin first is a mistake, like dropping the nickel, where 30 cents is DDD,
not QPPPPP.

This comes at the cost of runtime performance / memory usage of the table.
"""

import argparse
from itertools import accumulate
from operator import itemgetter

from coins import COINS, render_counts, validate_coins

# The largest amount the CLI will compute.  The dynamic programming solution
# builds a table proportional to this, so it is a guard.
MAX_AMOUNT = 1000


def coin_table(target, coins=COINS):
    """
    Returns the coins making up every amount from zero through `target`,
    using None for amounts this coin set cannot reach.

    Raises ValueError when `target` is outside the supported range, or when a
    coin value isn't a positive integer.

    Each amount is solved from smaller amounts already solved: try adding
    each coin to the best solution for the remaining amount, then keep the
    candidate using the fewest coins. Working upward from zero guarantees
    that every required remainder has already been solved.

    Because solving an amount never needs to look back further than the
    largest coin value, the scan carries only a fixed-size window of recent
    answers rather than the entire growing DP table as its state.

    Coins are tried largest first. Since min() keeps the first candidate
    when lengths tie, equivalent minimum solutions prefer larger coins.
    This also keeps the chosen representation ordered largest first without
    requiring a separate sort.
    """

    if not 0 <= target <= MAX_AMOUNT:
        raise ValueError(f"Amount must be between 0 and {MAX_AMOUNT}")

    validate_coins(coins)

    largest_first = tuple(sorted(coins, key=itemgetter(1), reverse=True))

    lookback = max((value for _, value in coins), default=1)

    def solve(previous, amount):
        """
        Returns the window with the best representation of `amount` added.
        """

        coin_and_leftover = (
            (symbol, previous[value - 1])
            for symbol, value in largest_first
            if value <= amount  # A larger coin alone overshoots the amount.
        )

        # Keep only the coins whose leftover this coin set can actually make.
        candidates = (
            (symbol,) + leftover
            for symbol, leftover in coin_and_leftover
            if leftover is not None
        )

        # The winner is the representation using the fewest coins.
        best = min(candidates, key=len, default=None)

        return ((best,) + previous)[:lookback]

    # Zero cents needs no coins; every later amount is built from the ones
    # before it, and each step of the scan hands back its own answer first.
    windows = accumulate(range(1, target + 1), solve, initial=((),))

    return tuple(window[0] for window in windows)


def change_table(target, coins=COINS):
    """
    Returns a table where table[amount] is the shortest coin string for that
    amount, or None when the coins cannot add up to it.

    The same table as coin_table, read as text rather than as data; None
    survives rendering, since an unreachable amount has no representation.
    """

    return tuple(
        None if taken is None else "".join(taken) for taken in coin_table(target, coins)
    )


def represent_coins(amount, coins=COINS):
    """
    Returns the shortest coin string for the given amount, or None if
    unreachable.

    Reaching one amount means solving every amount below it, so a caller
    wanting a range should build the table once instead of calling this per
    amount, which is what main does.
    """

    return change_table(amount, coins)[-1]


def main():
    """
    Command-line interface for the Coin Change problem solution.

    Dynamic Programming solution.
    """

    parser = argparse.ArgumentParser(
        description="Dynamic programming solution for coin change."
    )
    parser.add_argument(
        "--min", type=int, required=True, help=f"Starting value (0-{MAX_AMOUNT})"
    )
    parser.add_argument(
        "--max", type=int, required=True, help=f"Ending value (0-{MAX_AMOUNT})"
    )
    args = parser.parse_args()

    if not 0 <= args.min <= MAX_AMOUNT or not 0 <= args.max <= MAX_AMOUNT:
        parser.error(f"--min and --max must be between 0 and {MAX_AMOUNT}")

    if args.max < args.min:
        parser.error(f"--max ({args.max}) must not be less than --min ({args.min})")

    # Built once rather than per amount
    table = coin_table(args.max, COINS)

    # Iterate over the input range of amounts, from args.min to args.max,
    # and print the count of each denomination for each amount.
    for cents in range(args.min, args.max + 1):
        taken = table[cents]

        # Display output separate from logic, so that the output can
        # be captured and used in other scripts or pipelines.
        result = "IMPOSSIBLE" if taken is None else render_counts(taken)
        print(f"{cents} | {result}")


if __name__ == "__main__":
    main()

"""
The Greedy algorithm is a simple and efficient way to understand the smallest
representation of coins for a given amount, given the coin definition.

If the coin definition changes, like removing the nickel, this implementation
is not optimal, nor for arbitrary coin definitions.

To determine if a coinset is canonical we could implement the Kozen & Zaks
algorithm and run that during module load, tests, or as a way to validate a
different coinset.  This would determine if the greedy algorithm is
guaranteed to produce the optimal solution.

ref: https://www.cs.cornell.edu/~kozen/Papers/change.pdf

For arbitrary coin definitions, see the solution in main_coin_challenge_dp.py,
which uses a dynamic programming approach to find the optimal solution.

"""

import argparse
from functools import reduce
from operator import itemgetter

from coins import COINS, render_counts, validate_coins

MAX_AMOUNT = 1000


def take_coins(amount, coins=COINS):
    """
    Starting with the largest coin, take as many as possible and then move to
    the next largest coin until the amount is reduced to zero.

    Raises ValueError when a coin value isn't a positive integer.
    """

    validate_coins(coins)

    # Sorted here to be defensive against coin definitions that are not largest first.
    largest_first = tuple(sorted(coins, key=itemgetter(1), reverse=True))

    def take(state, coin):
        """Takes as many of `coin` that fit"""
        taken, rest = state
        symbol, value = coin
        count, remainder = divmod(rest, value)

        return taken + (symbol,) * count, remainder

    # Anything still owed at the end could not be paid with these coins
    taken, owed = reduce(take, largest_first, ((), amount))
    return taken if owed == 0 else None


def represent_coins(amount, coins=COINS):
    """
    Returns the shortest coin string for the given amount, or None when the
    coins cannot pay it exactly.

    This simple function separates the logic of taking coins from the display
    of the result, so that the output can be captured and used in other
    scripts or pipelines.
    """

    # Validate the input amounts
    if amount < 0 or amount > MAX_AMOUNT:
        raise ValueError(f"Amount must be between 0 and {MAX_AMOUNT}")

    taken = take_coins(amount, coins)

    return None if taken is None else "".join(taken)


def main():
    """
    CLI interface for running this code as a script.
    """

    parser = argparse.ArgumentParser(description="Minimalistic Coin Representator.")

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

    # Iterate over the input range of amounts, from args.min to args.max,
    # and print the count of each denomination for each amount.
    for iter_index in range(args.min, args.max + 1):
        taken = take_coins(iter_index, COINS)

        # Display output separate from logic, so that the output can
        # be captured and used in other scripts or pipelines.
        result = "IMPOSSIBLE" if taken is None else render_counts(taken)
        print(f"{iter_index} | {result}")


if __name__ == "__main__":
    main()

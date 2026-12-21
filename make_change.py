"""
Point of sale change making: the change owed to a patron, in the fewest
bills and coins.

The change is a single amount, so the greedy solver from
main_coin_challenge_greedy.py is enough. US denominations are canonical,
which means taking the largest denomination first is optimal, and greedy
needs no table sized to the amount, so any transaction amount works.

Amounts are handled as integer cents. Money typed as dollars is parsed by
pattern rather than as a float, so 19.99 can't turn into 19.989999 and
19.999 is refused rather than rounded.
"""

import argparse
import re
from argparse import ArgumentTypeError

from coins import DENOMINATIONS, render_counts
from main_coin_challenge_greedy import take_coins

# Dollars, cents, or both: "20", "19.99", ".5".  At most two cent digits.
MONEY = re.compile(r"(?P<dollars>\d*)(?:\.(?P<cents>\d{0,2}))?")


def parse_dollars(text):
    """
    Returns the count of cents in `text`, an amount typed as dollars.

    Raises ArgumentTypeError when `text` isn't dollars and cents, so that
    argparse reports the mistake for a type=parse_dollars argument.
    """

    match = MONEY.fullmatch(text)

    if match is None or not any(match.groups()):
        raise ArgumentTypeError(f"{text!r} is not dollars and cents, like 19.99")

    dollars, cents = match.group("dollars"), match.group("cents") or ""

    return int(dollars or 0) * 100 + int(cents.ljust(2, "0"))


def format_dollars(cents):
    """Returns `cents` as dollars with two cent digits, like 30.01."""

    return f"{cents // 100}.{cents % 100:02d}"


def make_change(amount, paid, denominations=DENOMINATIONS):
    """
    Returns the bills and coins owed to a patron who paid `paid` cents for
    an `amount` cent transaction, largest first, or None when the
    denominations can't make the change exactly.

    Raises ValueError when `paid` is less than `amount`.
    """

    if paid < amount:
        owed, given = format_dollars(amount), format_dollars(paid)
        raise ValueError(f"paid ({given}) is less than amount ({owed})")

    return take_coins(paid - amount, denominations)


def main():
    """
    Command-line interface for making change.
    """

    parser = argparse.ArgumentParser(
        description="Prints the change owed to a patron, in the fewest bills and coins."
    )
    parser.add_argument(
        "--amount",
        type=parse_dollars,
        required=True,
        help="the transaction amount in dollars, like 19.99",
    )
    parser.add_argument(
        "--paid",
        type=parse_dollars,
        required=True,
        help="the money the patron handed over, in dollars, like 50",
    )
    args = parser.parse_args()

    try:
        taken = make_change(args.amount, args.paid, DENOMINATIONS)
    except ValueError as error:
        parser.error(str(error))

    # Display output separate from logic, so that the output can
    # be captured and used in other scripts or pipelines.
    result = "IMPOSSIBLE" if taken is None else render_counts(taken)
    print(f"{format_dollars(args.paid - args.amount)} | {result}")


if __name__ == "__main__":
    main()

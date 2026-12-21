"""
Tests for the command line entry points of both solutions.

Both CLIs accept the same arguments and must reject the same mistakes, so
the scripts are the parameter and every case runs against each of them.
"""

import subprocess
import sys

import pytest

SCRIPTS = ("main_coin_challenge_greedy.py", "main_coin_challenge_dp.py")


def run(script, *arguments):
    """Runs a solution as a subprocess, the way a user actually invokes it."""
    return subprocess.run(
        [sys.executable, script, *arguments],
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.parametrize("script", SCRIPTS)
def test_rejects_max_below_min(script):
    """Test an inverted range."""
    result = run(script, "--min=50", "--max=10")

    assert result.returncode == 2  # argparse's exit code for a bad argument
    assert "--max (10) must not be less than --min (50)" in result.stderr
    assert result.stdout == ""


@pytest.mark.parametrize("script", SCRIPTS)
def test_accepts_equal_min_and_max(script):
    """The boundary is allowed: one amount is a legitimate range."""
    result = run(script, "--min=41", "--max=41")

    assert result.returncode == 0
    assert result.stdout.strip().endswith("41 | 1Q 1D 1N 1P")


@pytest.mark.parametrize("script", SCRIPTS)
def test_prints_the_count_of_each_denomination(script):
    """A denomination that isn't used is left out rather than shown as zero."""
    result = run(script, "--min=30", "--max=30")

    assert result.returncode == 0
    assert result.stdout.strip() == "30 | 1Q 1N"


@pytest.mark.parametrize("script", SCRIPTS)
def test_prints_every_amount_in_the_range(script):
    """The happy path still spans min to max inclusive."""
    result = run(script, "--min=1", "--max=5")

    assert result.returncode == 0
    assert len(result.stdout.splitlines()) == 5


@pytest.mark.parametrize("script", SCRIPTS)
@pytest.mark.parametrize(
    "arguments", (("--min=1", "--max=5000"), ("--min=-1", "--max=5"))
)
def test_rejects_amounts_outside_the_supported_range(script, arguments):
    """The bound is a guard on the dp table, so it is enforced at the edge."""
    result = run(script, *arguments)

    assert result.returncode == 2
    assert "must be between 0 and 1000" in result.stderr
    assert result.stdout == ""


def test_change_prints_the_change_and_its_denominations():
    """$19.99 paid with $50 is $30.01: a twenty, a ten, and a penny."""
    result = run("make_change.py", "--amount=19.99", "--paid=50")

    assert result.returncode == 0
    assert result.stdout == "30.01 | 1$20 1$10 1P\n"


def test_change_for_an_exact_payment_is_nothing():
    """Exact payment still prints a line, with no denominations after the bar."""
    result = run("make_change.py", "--amount=20", "--paid=20.00")

    assert result.returncode == 0
    assert result.stdout == "0.00 | \n"


def test_change_handles_any_transaction_amount():
    """There's no ceiling: a very large sale still makes change."""
    result = run("make_change.py", "--amount=1234567.89", "--paid=2000000")

    assert result.returncode == 0
    assert result.stdout == "765432.11 | 7654$100 1$20 1$10 2$1 1D 1P\n"


def test_change_rejects_an_underpayment():
    """Not enough money is reported the way argparse reports a bad argument."""
    result = run("make_change.py", "--amount=19.99", "--paid=10")

    assert result.returncode == 2
    assert "paid (10.00) is less than amount (19.99)" in result.stderr
    assert result.stdout == ""


@pytest.mark.parametrize(
    "arguments", (("--amount=19.999", "--paid=50"), ("--amount=19.99", "--paid=-5"))
)
def test_change_rejects_text_that_is_not_money(arguments):
    """Fractional cents and negative money are argparse errors."""
    result = run("make_change.py", *arguments)

    assert result.returncode == 2
    assert "is not dollars and cents, like 19.99" in result.stderr
    assert result.stdout == ""


@pytest.mark.parametrize("arguments", (("--amount=19.99",), ("--paid=50",), ()))
def test_change_requires_both_amounts(arguments):
    """Both the transaction and the payment are required."""
    result = run("make_change.py", *arguments)

    assert result.returncode == 2
    assert "required" in result.stderr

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
    assert result.stdout.strip().endswith("41 | QDNP")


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

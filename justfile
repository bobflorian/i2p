setup:
    uv sync
    uv run pre-commit install

lint:
    uv run pre-commit run --all-files

test:
    uv run pytest

check: lint test

tox:
    uv run tox

run-simple:
    uv run python main_coin_challenge_greedy.py --min=1 --max=100

run-complex:
    uv run python main_coin_challenge_dp.py --min=1 --max=100

run-error:
    uv run python main_coin_challenge_dp.py --min=1000 --max=1

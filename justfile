setup:
    uv sync
    uv run pre-commit install --install-hooks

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

run-change:
    uv run python make_change.py --amount=19.99 --paid=50

run-error:
    uv run python main_coin_challenge_dp.py --min=1000 --max=1

metrics:
    uv run radon cc . -a -s -nb --exclude '.venv/*,.tox/*'

metrics-worst:
    uv run radon cc . -s -nd --exclude '.venv/*,.tox/*'

metrics-mi:
    uv run radon mi . -s --exclude '.venv/*,.tox/*'

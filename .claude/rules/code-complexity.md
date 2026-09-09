---
paths:
  - "**/*.py"
---

# Code complexity (radon)

All new Python code must meet cyclomatic complexity standards measured by radon.

## Complexity grades

| Grade | CC Score | Acceptable? |
|-------|----------|-------------|
| A | 1-5 | ✅ Target - simple, easy to test |
| B | 6-10 | ✅ Acceptable - moderate complexity |
| C | 11-20 | ⚠️ Ask first - requires justification |
| D | 21-30 | ❌ Never - must refactor |
| E | 31-40 | ❌ Never - must refactor |
| F | 41+ | ❌ Never - must refactor |

## Requirements

- **Run radon after writing new functions** to check complexity (see below)
- **Target grade A or B** for all new code
- **Ask before writing grade C code** - explain why the complexity is necessary
- **Never write grade D, E, or F code** - break into smaller functions instead

## Enforcement

Ruff enforces the ceiling. Rule `C901` (McCabe complexity, the same metric radon grades) is
enabled in `pyproject.toml` with `max-complexity = 10`, so any function above grade B fails
`just lint` and the pre-commit hook. A `C901` failure is the signal to stop and ask, not to
add a `noqa` comment. Radon remains the reporting tool for grades and averages.

## Checking complexity

radon is in the `dev` dependency group, so `just setup` installs it. Run it through
`uv run`:

```bash
# Quick overview of problem areas
uv run radon cc . -a -s -nb --exclude '.venv/*,.tox/*'

# See most complex functions (grade D+)
uv run radon cc . -s -nd --exclude '.venv/*,.tox/*'

# Check a specific file
uv run radon cc path/to/module.py -s
```

The `justfile` wraps the same commands:

```bash
just metrics        # grades for every function, with the average
just metrics-worst  # only functions at grade D or worse
just metrics-mi     # maintainability index per module
```

## Reducing complexity

High complexity usually means too many branches (if/elif/else, loops, try/except). Fix by:

- Extracting helper methods for logical chunks
- Using early returns to reduce nesting
- Replacing complex conditionals with lookup dictionaries
- Breaking large functions into smaller, focused ones

## Where complexity accumulates

Table-building loops and CLI argument handling are the usual places where branching piles
up. Keep each decomposed:

- Core logic: keep computation pure and separate from printing and argument parsing. A
  function that computes and also formats is already two functions.
- CLI: validate arguments in one place and let the core function assume valid input,
  rather than re-checking bounds inside the loop.
- Lookup data: express it as data in one module, not as a chain of `elif` branches.

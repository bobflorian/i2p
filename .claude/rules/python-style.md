---
paths:
  - "**/*.py"
---

# Python code style

## General style

- Follow the Google Python Style Guide for Python code structure and formatting.
- Never add inline imports or from statements. Always add them at the top of the unit.
- Use Google style docstrings for classes and functions.
- Use 4-space indentation for Python code.
- Follow PEP 8 conventions for Python code.
- Organize imports in this order: standard library, third-party, internal modules.

## Comment guidelines

- Module docstrings: 1-2 lines explaining core purpose/function.
- Class docstrings: Single line explaining role/responsibility.
- Method docstrings: Brief description of function, parameters, and return values.
- Inline comments: Only for non-obvious code or key functionality.
- Use concise language, avoid excessive verbosity.
- Include `# pragma: no cover` comments only when necessary for code that shouldn't be
  included in coverage metrics.

## Naming conventions

- Use snake_case for Python variables and functions.
- Use PascalCase for classes.
- Use UPPER_SNAKE_CASE for module-level constants.

## Project conventions

- Docstring prose, `argparse` help text, and reader-facing comments follow
  [the documentation style rules](documentation-style.md). That file loads only
  when you edit Markdown, so read it before you write or rewrite a docstring.
- Add type hints to every parameter and return. Type hints don't replace the parameter
  and return descriptions in the docstring.
- Use `pathlib.Path` for paths; don't pass paths as strings.
- Use dataclasses for configuration objects.
- Use the standard library `logging` module with a module-level
  `logger = logging.getLogger(__name__)`.
- Catch specific exception types. Don't catch bare `Exception` without logging what
  happened and re-raising or recording it.
- Prefer pure functions over classes that carry state, and keep core logic free of
  printing and argument parsing so it stays directly testable.
- Share constants and lookup tables through one module rather than redefining them.
- Document any precondition the caller must meet, such as an ordering the function relies
  on. State the assumption in the docstring.

### Docstring example

```python
def top_scores(scores: dict[str, int], limit: int) -> list[tuple[str, int]]:
    """Returns the highest scores, best first.

    Assumes every score is non-negative.

    Args:
        scores: A mapping from player name to score.
        limit: The maximum number of entries to return.

    Returns:
        Up to `limit` (name, score) pairs, highest score first.

    Raises:
        ValueError: If `limit` is negative.
    """
```

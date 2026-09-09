# CLAUDE.md

Project instructions for Claude Code. This file carries the project context. Detailed rules
live in `.claude/rules/`.

## Project setup

- Python, managed with uv. The interpreter version is pinned in `.python-version`. Never
  call `pip`; use `uv run`, `uv sync`, and `uvx`.
- Runtime dependencies are listed in `pyproject.toml`. Keep the footprint small; the
  standard library covers most needs.
- Dev tooling is in the `dev` dependency group in `pyproject.toml`: pytest, tox, pre-commit,
  ruff, and radon. `just setup` runs `uv sync` and installs the pre-commit hook
  environments, so every tool is present after setup. The pre-commit ruff hook is pinned
  separately in `.pre-commit-config.yaml`; bump that `rev` and the `ruff` dev dependency
  together.
- Tests live in `tests/`. tox runs them across the interpreter versions in `tox.ini`.
- Run `just --list` to see every recipe. The ones you use most:

```bash
just setup          # uv sync, then install the pre-commit hooks and their environments
just test           # pytest
just lint           # pre-commit on all files: ruff check, ruff format, bandit
just check          # lint, then test
just tox            # pytest under each installed Python version
just metrics        # radon cyclomatic complexity for every function
```

## Rules

Rules in `.claude/rules/` load in two ways. A rule with no `paths` frontmatter loads in
every session. A rule with `paths` loads when you read or edit a matching file. Multiple
matching rules all apply.

| Rule | Loads for | Covers |
|---|---|---|
| `python-style.md` | `**/*.py` | Google style, imports, docstrings, naming, project conventions |
| `code-complexity.md` | `**/*.py` | radon grades, the ruff ceiling, how to reduce branching |
| `documentation-style.md` | `**/*.md` | Google developer documentation style guide, condensed |

The documentation rule also governs docstrings, `argparse` help text, and commit messages.
Because it loads only for Markdown, read it before you write prose inside a Python file.

## Permissions

`.claude/settings.json` pre-approves the commands in the recipe list, plus `pytest`,
`ruff`, `pre-commit`, and `radon` invoked directly or through `uv run`. Run them without
asking.

Ask first before you do any of the following:

- Add a dependency, including a dev dependency. Every addition widens the install and
  review surface, so the person owning the project decides.
- Change a public interface: a CLI contract (flags, defaults, output format), a module's
  exported functions, or shared configuration data that other modules read.
- Commit or push. Don't do either unless you're asked to.

## Working style

**Surgical changes.** Touch only what the request needs. Don't reformat, rename, or
"improve" adjacent code, and match the existing style even where you'd choose otherwise.
Remove imports or helpers that your change made unused. If you notice unrelated dead code
or a typo elsewhere, mention it and leave it alone.

**Goal-driven execution.** Before you start, turn the request into something checkable.
"Add validation" becomes "write tests for the invalid inputs, then make them pass." "Fix
the bug" becomes "write a test that reproduces it, then make it pass." For multi-step work,
state a short plan where each step names its check, and run the check before moving on.

**Planning and analysis.** When you're asked for a plan, an analysis, or documentation,
deliver that. Don't write implementation code unless the request asks for it.

**Ambiguity.** When a request has more than one reasonable reading and the readings lead
to materially different work, present the readings and ask. Otherwise make the routine
call, say which reading you chose, and proceed.

**Verify before you claim success.** Run the command, read the output, and paste the
relevant part into your reply. If a check fails, report the failure and the output rather
than describing the intent. Confirm state changes, deletions, and fixes the same way; don't
assume a command did what its name suggests.

**Complexity.** Target radon grade A or B for every function. Ruff rule `C901` fails
`just lint` above a McCabe complexity of 10, which is the top of grade B. Treat that failure
as the cue to ask and explain why the branching is necessary, not as a cue to add `noqa`.
Never write grade D or worse.

## Environment notes

- Check `uv run python --version` before assuming a language feature. The project virtual
  environment follows `.python-version`; tox may exercise older and newer interpreters.
- Machine-specific settings, such as excluding an unrelated global `CLAUDE.md` file through
  `claudeMdExcludes`, belong in `.claude/settings.local.json`, which is gitignored.

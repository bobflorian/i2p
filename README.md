# README.md

## Development environment

- uv for python environment setup
- justfile for command convenience
- tox for testing multiple versions of python with pytest
- pre-commit for managing linting, brief security scan with Bandit.

## Usage

- **Setup** - `just setup`
- **Lint** - `just lint`
- **Tests** - `just test`
- **Check** - `just check` (runs lints and tests)
- **Tox Tests** - `just tox` (runs tox over three python versions)
- **Run Simple Solution** - `just run-simple` ( runs from 1 to 100 coins )
- **Run Complex Mode** - `just run-complex` (run from 1 to 100 coins )


### Copy of problem instructions

Using functional python, determine how to represent a given amount of money using the minimum number of coins possible.

1 cent coins are abbreviated as P
5 cent coins are abbreviated as N
10 cent coins are abbreviated as D
25 cent coins are abbreviated as Q


Iterate from 1 to 100 cents and print your representation for each value.

Example output:
1 | P

2 | PP

3 | PPP

4 | PPPP

5 | N


Use whatever tools you like. We’re big fans of VSCode, but you’re welcome to use whatever environment you’re proficient with. This is your opportunity to show off. Think about the technical design of the solution, and how the program is structured. How will you test your application? We’ll be walking through your solution together during your interview, so make sure it’s running locally and you can share your screen via Teams.

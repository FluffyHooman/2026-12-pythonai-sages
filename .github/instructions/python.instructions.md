---
applyTo: "**/*.py"
---

# Python Instructions

These rules apply to Python source files in the repository.
They are derived from the project requirements and stylistic decisions made during development.

## Interpreter and style

- Target Python 3.14 features and syntax. Tests and CI must run with the same minor version when possible.
- Follow PEP 8 for formatting and organizational conventions.
- Use descriptive names; avoid single-letter or two-letter variables except in short loops or comprehensions.
- Use exactly the same quotes for strings as Python REPL output would (single quotes in most cases).

## Naming

- Functions and variables: snake_case
- Classes: PascalCase
- Constants: UPPER_CASE
- Instance method first parameter: `self`
- Classmethod first parameter: `cls`
- Metaclass first parameter: `mcs`

## Types and annotations

- Add type annotations to all public functions and methods.
- Prefer built-in generic types: `list`, `dict`, `tuple`, `set`.
- Use `| None` for nullable types; use `|` for unions (Python 3.14 syntax).
- Avoid `Any` unless unavoidable; prefer precise types.
- Use `ClassVar[...]` for class-level constants when appropriate.

## Tests

- Use `doctest` for doc tests and usage examples.
- Use `unittest` for unit tests.
- Use `unittest.mock` for mocking and patching.
- Use `behave` for acceptance tests (BDD) if needed.
- Split tests by concern: one TestCase class per file (e.g. `tests/test_name.py`, `tests/test_health.py`, `tests/test_position.py`).
- Doctests should not duplicate unit tests.

## Packaging & runtime

- Packaging and runtime build rules are consolidated in `.github/skills/build.skill.md`. See that file for authoritative guidance on packaging formats, build commands, CI steps, and artifact locations (e.g., `dist/`).
- Prefer minimal external dependencies, avoid unnecessary packages, and use standard library modules when possible (exceptions: `django`, `pandas`, `numpy`).
- When external dependencies are required, list and pin them in `pyproject.toml` as described by the build skill.

## Safety and repository hygiene

- Do not commit virtual environments or generated site-packages (`.venv/`, `__pycache__/`, `*.pyc`, `*.pyo`, `*.pyd`, `build/`, `dist/`, `*.egg-info/`). Add them to `.gitignore`.

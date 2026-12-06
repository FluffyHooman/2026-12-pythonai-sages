---
applyTo: "**/*.md"
---

# Markdown Instructions

Documentation files must be clear, concise, and follow the repository conventions. These rules apply to all Markdown files in the project.

## Language and tone

- Use English for all documentation and commit messages added as part of the change.
- Be concise and factual; prefer short examples and code snippets.

## Structure and headers

- Use ATX headings (`#`, `##`, `###`).
- Every file may have exactly one `#` top-level header (the document title).
- Use `##` for main sections and `###` for subsections. Do not use `####` or deeper headings.
- Keep nesting no deeper than 3 levels; prefer 2.
- Never use underlined headers (`===` or `---` or `***`) for header, section or subsection titles.

## Readme-specific rules

- Update README.md with a repository map on every feature or structural change. The map should list where to find key files, classes, methods, functions, and variables.
- Include short use-cases as doctest code examples under a `Usage` section; do not duplicate unit tests in the README.

## Code examples and doctests

- Use fenced code blocks with `pycon` for interactive Python examples and `python` for plain code blocks.
- Keep examples minimal and executable as doctests where possible.

## Formatting

- Use standard Markdown syntax for lists, links, images, and code blocks.
- Keep files focused; split long guides into `docs/` subpages (e.g. `docs/spec`, `docs/adr`, `docs/examples`).

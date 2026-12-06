---
applyTo: "**/*.rst"
---

# ReStructuredText (ReST) Instructions

Documentation files must be clear, concise, and follow the repository conventions.
These rules apply to all ReStructuredText (`*.rst`) files in the project.

## Language and tone

- Use English for all edits.
- Use English in variable names, function names, and class names in code examples.
- Be concise and factual; prefer short examples and code snippets.

## Structure and headers

- Use equal signs (`=`) for top-level headers (Header 1).
- Use dashes (`-`) for second-level headers (Header 2).
- Use carets (`^`) for third-level headers (Header 3).
- Never exceed 3 levels of headers; prefer 2.

## Code examples and doctests

- Use examples with `User`, `Admin` classes and `login`, `logout` methods for examples.
- Use `alice`, `bob`, `carol`, `dave`, `eve`, `mallory` for variables in code examples.
- Avoid code blocks; prefer code examples starting with `>>>` or `...`.
- Avoid using `.. code-block::` for Python code.
- Keep examples minimal and executable as doctests where possible.

## Lists

- Use `1.`, `2.`, `3.` for ordered lists.
- Use `*` for unordered lists.
- Use `-` for sublists.
- Avoid nested lists where possible.

## Formatting

- Prefer syntax compatible with Markdown; avoid ReStructuredText-specific syntax unless necessary.

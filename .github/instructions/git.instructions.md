---
applyTo: "**/*"
---

# Git Usage Instructions

These rules govern how automation agents and contributors must interact with Git in this repository.

## Rules

- Do not commit directly to `main` or `master`.
- Always work on a feature branch; and create a pull request for review before merging.
- Never use force-push (`git push --force`). If a force-push is necessary, request explicit approval and provide a safe plan.
- Avoid destructive commands (e.g., `git reset --hard`, `git checkout --`, `git clean -fdx`). If such actions are necessary, request explicit approval and provide a safe plan.
- If merges are required, present the merge plan and potential conflicts; do not perform the merge.
- Do not commit virtualenvs (`.venv`, `venv`, etc.) or other generated files. Use `.gitignore` to exclude them.

## Commit message

Commit message guidance (suggested, not required):
- Use short summary line, optional longer description.

## Rationale

These constraints ensure human review of changes and prevent unexpected repository state modifications by automated agents.

---
applyTo: "**/features/**"
---

# behave / BDD Instructions

Use the behave BDD framework for high-level behavioral tests
(Gherkin .feature files + step implementations).

## Rules

- Write scenarios in Gherkin using clear Given/When/Then steps that map directly to the functional requirements in docs/spec/*.md.
- Keep scenarios small and focused; one behavior per scenario.
- Add comments to feature files to explain the context and purpose of each scenario.
- Place feature files under `features/` and step implementations under `features/steps/`.
- Step implementations must be pure-Python and deterministic where possible. Avoid network calls, long sleeps or non-deterministic side effects.
- Use the same Position value object and Dragon API as unit tests: create Dragon(name), read dragon.position_x/position_y, call dragon.set_position(x,y).
- Feature files should be treated as documentation: keep them readable and linked from docs/spec/*.md.
- Ensure `behave` is declared in `pyproject.toml` dependencies so CI can install it.

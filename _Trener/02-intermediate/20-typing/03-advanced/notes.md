---
url: https://python3.info/intermediate/typing/advanced.html
---

# Typing Advanced

```pycon



```

## Union
* Used to inform static type checker that the variable should either `X` or `Y`
* Since Python 3.10: `PEP-604` -- Allow writing union types as `X | Y`
* `int | str == str | int`
* Could be with more than two types

```pycon



```

## Optional
* Used to inform static type checker that the variable should be `X` or `None`
* Since Python 3.10: `PEP-604` -- Allow writing union types as `X | Y`
* `int | None == None | int`
* Could be with more than two types

```pycon



```

## Final
* Used to inform static type checker the value should not change
* Used to define constants
* Since Python 3.8: `PEP-591` -- Adding a final qualifier to typing

```pycon



```

## Literal
* Since Python 3.8: `PEP-586` -- Literal Types
* Literal de-duplicates parameters
* Equality comparisons of Literal objects are not order dependent
* https://docs.python.org/3/library/typing.html#typing.Literal

```pycon



```

## Any

```pycon



```


---
url: https://python3.info/intermediate/typing/callable.html
---

# Typing Callable
* Before Python 3.9 you need `from typing import List, Set, Tuple, Dict`
* Since Python 3.9: `PEP-585` -- Type Hinting Generics In Standard Collections

```pycon



```

## Parameters
* Required Parameters
* Optional Parameters
* Mixed Parameters

```pycon



```

## Union and Optional

```pycon



```

## Return
* Return Type
* Return Union
* Return Optional

```pycon



```

## Return None

```pycon



```

## NoReturn

```pycon



```

## Exception

```pycon



```

## Literal
* Literal de-duplicates parameters
* Equality comparisons of Literal objects are not order dependent
* https://docs.python.org/3/library/typing.html#typing.Literal

```pycon



```

## Callable
* Function is Callable
* `Callable`
* `Callable[[int, int], float]` is a function of `(int, int) -> float`
* `Callable[..., float]` is a function of `(int, int) -> float`
* There is no syntax to indicate optional or keyword arguments
* (rejected) pep:`677` - Callable Type Syntax - https://peps.python.org/pep-0677/
* https://docs.python.org/3/library/typing.html#typing.Callable

```pycon



```

## Convention

```pycon



```


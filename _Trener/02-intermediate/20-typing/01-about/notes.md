---
url: https://python3.info/intermediate/typing/about.html
---

# Typing About
* Also known as: "type annotations", "type hints", "gradual typing"
* Types are not required, and never will be
* Good IDE will give you hints
* Types are used extensively in system libraries
* More and more books and documentations use types
* Introduced in Python 3.5
* To type check use: `mypy`, `pyre-check`, `pytypes`
* https://typing.readthedocs.io/en/latest/

```pycon



```

## Rationale

```pycon



```

## Problem

```pycon



```

## Runtime Validation
* `if` + `isinstance()` checks the type at runtime
* `if` + `type()` checks the type at runtime
* `assert` `type()` checks the type at runtime
* raises `TypeError` if the type is wrong

```pycon



```

## Static Validation

```pycon



```

## Python 2.X

```pycon



```

## Python 2.7

```pycon



```

## Python 3.0

```pycon



```

## Python 3.5

```pycon



```

## Typing PEPs
* https://peps.python.org/topic/typing
* Since Python 3.5: `PEP-484` -- Type Hints
* Since Python 3.6: `PEP-526` -- Syntax for Variable Annotations
* Since Python 3.8: `PEP-544` -- Protocols: Structural subtyping (static duck typing)
* Since Python 3.9: `PEP-585` -- Type Hinting Generics In Standard Collections
* Since Python 3.10: `PEP-604` -- Allow writing union types as X | Y
* PEP 482 - `literature overview on type hints`
* PEP 483 - `background on type hints`
* PEP 484 - `type hints`
* PEP 526 - `variable annotations and ClassVar`
* PEP 544 - `Protocol`
* PEP 561 - `distributing typed packages`
* PEP 563 - `from __future__ import annotations`
* PEP 585 - `subscriptable generics in the standard library`
* PEP 586 - `Literal`
* PEP 589 - `TypedDict`
* PEP 591 - `Final`
* PEP 593 - `Annotated`
* PEP 604 - `union syntax with |`
* PEP 612 - `ParamSpec`
* PEP 613 - `TypeAlias`
* PEP 646 - `variadic generics and TypeVarTuple`
* PEP 647 - `TypeGuard`
* PEP 649 - `(draft), from __future__ import co_annotations`
* PEP 655 - `Required and NotRequired`
* PEP 673 - `Self`
* PEP 675 - `LiteralString`
* PEP 677 - `(rejected), (int, str) -> bool callable type syntax`
* PEP 681 - `@dataclass_transform()`
* PEP 688 - `Buffer`
* PEP 692 - `Unpack[TypedDict] for **kwargs`
* PEP 695 - `class Class[T]: type parameter syntax`
* PEP 696 - `(draft), defaults for type variables`
* PEP 698 - `@override`
* PEP 702 - `(draft), @deprecated()`
* PEP 705 - `(draft), TypedMapping`

```pycon



```

## Errors
* Types are not Enforced
* This code will run without any problems
* Types are not required, and never will be
* Although `mypy`, `pyre-check` or `pytypes` will throw error

```pycon



```

## Annotation
* Annotation and definition can be separated

```pycon



```

## Annotation is not Definition

```pycon



```

## Dynamic Typing
* good: fast development
* bad: runtime errors (in projects with many developers)

```pycon



```

## Static Typing
* good: no runtime errors
* bad: slow development

```pycon



```

## Gradual Typing
* good: fast development
* good: no runtime errors

```pycon



```

## Checkers
* `mypy` - written in Python, reference implementation for type checkers (developed by Python Software Foundation)
* `pyre-check` - written in OCaml, optimized for performance (developed by Facebook/Meta)
* `pyrefly` - written in Rust, type checker and language server, lightning-fast (developed by Facebook/Meta)
* `pyright` - written in TypeScript, full-featured, standards-based, designed for high performance (developed by Microsoft)
* `pytype` - written in Python, uses inference instead of gradual typing - works even without annotations (developed by Google)
* `ty` - written in Rust, part of the `ruff`, `uv` family (developed by Astral/OpenAI)
* `pyrefly` - written in Rust, fast type checker and language server for Python with powerful IDE features (developed by Astral/OpenAI)

```pycon



```

## Further Reading
* https://youtu.be/_x1eWA-uQgE
* https://typing.readthedocs.io/en/latest/
* https://www.infoq.com/presentations/dynamic-static-typing/
* https://github.com/pandas-dev/pandas/blob/8fd2d0c1eea04d56ec0a63fae084a66dd482003e/pandas/core/frame.py#L505

```pycon



```


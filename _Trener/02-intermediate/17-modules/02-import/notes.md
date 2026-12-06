---
url: https://python3.info/intermediate/modules/import.html
---

# Module Import

```pycon



```

## Importing modules

```pycon



```

## Import module
* `import ...`

```pycon



```

## Importing function from module
* `from ... import ...`

```pycon



```

## Import and alias
* `import ... as ...`

```pycon



```

## Relative imports
* `from . import ...`
* `from .. import ...`

```pycon



```

## What is Python Module
* Every Python file is a module
* Every directory with `__init__.py` file is a module
* Python does not recognize whether it is a file or dir with init
* Useful when you start simple, and then expand
* Usually `__init__.py` is empty
* If you define `__all__: list[str]` in `__init__.py` it will import only those functions when `from MODULE import *`

```pycon



```

## Python file is a module

```pycon



```

## Directory with ``__init__.py`` file

```pycon



```

## Importing from own modules

```pycon



```

## Importing variable or constant from module

```pycon



```

## Importing submodules

```pycon



```

## Importing all

```pycon



```

## Importing objects from modules

```pycon



```

## Importing with aliases

```pycon



```

## Import path
* Watch-out module names which are the same as in stdlib

```pycon



```

## ``__name__``
* Zmienna `__name__` pozwala ustalić czy dany plik jest wykonywany czy importowany.
* Jeżeli dany plik jest wykonywany, zmienna `__name__` ustawiana jest na `'__main__'`.
* Jeżeli dany plik jest importowany jako moduł, zmienna `__name__` ustawiana jest na nazwę modułu.
* Jest to przydatne na przykład przy testowaniu modułów.

```pycon



```


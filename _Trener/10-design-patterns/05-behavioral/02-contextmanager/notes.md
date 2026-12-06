---
url: https://python3.info/design-patterns/behavioral/contextmanager.html
---

# Context Manager
* RAII - Resource acquisition is initialization
* `__enter__(self) -> self`
* `__exit__(self, *args) -> None`
* Since Python 3.10: Parenthesized context managers [#pydocpython310]_
* https://peps.python.org/pep-0707/
* Files
* Buffering data
* Database connection
* Database transactions
* Database cursors
* Locks
* Network sockets
* Network streams
* HTTP sessions
* Since Python 3.10: Parenthesized context managers [#pydocpython310]_
* gh-106 - (exc, val, tb) triplet to one value https://github.com/faster-cpython/ideas/issues/106

```pycon



```

## Problem

```pycon



```

## Solution

```pycon



```

## Contex Manager

```pycon



```

## Context Decorator Class
* Inherit from `contextlib.ContextDecorator`
* Class become context manager decorator
* Mind the brackets in decorator `@Timeit()`

```pycon



```

## Context Decorator Function
* Split function for parts before and after `yield`
* Code before `yield` becomes `__enter__()`
* Code after `yield` becomes `__exit__()`

```pycon



```

## Many Context Managers
* https://docs.python.org/3/whatsnew/3.10.html#parenthesized-context-managers
* Since Python 3.10: Parenthesized context managers [#pydocpython310]_

```pycon



```

## Context Manager in Tests

```pycon



```

## Future
* gh-106 - (exc, val, tb) triplet to one value https://github.com/faster-cpython/ideas/issues/106
* `__leave__()` https://github.com/faster-cpython/ideas/issues/550#issuecomment-1410120100
* https://docs.python.org/3/whatsnew/3.14.html#pending-removal-in-future-versions
* https://github.com/python/cpython/issues/89874

```pycon



```


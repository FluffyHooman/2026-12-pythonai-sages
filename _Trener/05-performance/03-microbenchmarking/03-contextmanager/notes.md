---
url: https://python3.info/performance/microbenchmarking/contextmanager.html
---

# Optimization Context Managers
* Context Managers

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


---
url: https://python3.info/advanced/functional-programming/memoization.html
---

# Functional Memoization

```pycon



```

## Problem
* Calling the same function with the same parameter
* Requires computation every time the function is called

```pycon



```

## Solution
* Memoization - remembering function results for given parameter
* Store information in external dict
* key: function parameter
* value: function call result for given parameter
* Dicts are very fast

```pycon



```

## Function Based Decorator

```pycon



```

## Class Based Decorator

```pycon



```

## Functools LRU Cache
* Least Recently Used
* Cache with limited size
* `from functools import lru_cache`
* `@lru_cache(maxsize=None)`

```pycon



```

## Functools Cache
* Cache with unlimited size

```pycon



```

## Performance
* Date: 2025-01-14
* Python: 3.13.1
* IPython: 8.31.0
* System: macOS 15.2
* Computer: MacBook M3 Max
* CPU: 16 cores (12 performance and 4 efficiency) / 3nm
* RAM: 128 GB RAM LPDDR5

```pycon



```


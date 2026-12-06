---
url: https://python3.info/performance/optimization/memoization.html
---

# Optimization Memoization

```pycon



```

## Problem
* Calling the same function with the same parameter
* Requires computation every time the function is called

```pycon



```

## Solution: Global Cache
* Memoization - remembering function results for given parameter
* Store information in external dict
* key: function parameter
* value: function call result for given parameter
* Dicts are very fast

```pycon



```

## Solution: Function Based Decorator

```pycon



```

## Solution: Class Based Decorator

```pycon



```

## Solution: Functools LRU Cache
* Least Recently Used
* Cache with limited size
* `from functools import lru_cache`
* `@lru_cache(maxsize=None)`

```pycon



```

## Solution: Functools Cache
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


---
url: https://python3.info/basics/type-iterable/recap.html
---

# Iterable Recap
* Recap information about `tuple`, `list` and `set`
* `tuple` - fast and memory efficient
* `list` - extensible and flexible
* `set` - unique elements, fast lookup

```pycon



```

## Tuple
* Immutable - cannot add, modify or remove items
* Stores elements of any type
* Keeps order of inserting elements
* Possible to getitem and slice
* Elements can duplicate
* One contingent block of data in memory
* Whole tuple must be defined at once

```pycon



```

## List
* Mutable - can add, remove, and modify items
* Stores elements of any type
* Keeps order of inserting elements
* Possible to getitem and slice
* Elements can duplicate
* Implemented in memory as list of references to objects
* Objects are scattered in memory

```pycon



```

## Set
* Mutable - can add, remove, and modify items
* Stores only **hashable** elements (int, float, bool, None, str, tuple)
* Does not keep order of inserting elements
* It is not possible to getitem and slice
* Elements cannot duplicate
* Set is unordered data structure and do not record element position or insertion

```pycon



```

## Memory Footprint
* Python 3.12
* Python 3.13

```pycon



```

## Memory

```pycon



```

## Performance
* Date: 2024-10-22
* Python: 3.13.0
* IPython: 8.28.0
* System: macOS 15.0.1
* Computer: MacBook M3 Max
* CPU: 16 cores (12 performance and 4 efficiency) / 3nm
* RAM: 128 GB RAM LPDDR5
* `O(n)` - lookup (contains) in list and tuple
* `O(1)` - lookup (contains) in set
* [#pywikiTimeComplexity]_

```pycon



```


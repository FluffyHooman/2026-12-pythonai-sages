---
url: https://python3.info/intermediate/iterator/about.html
---

# Iterator About
* Processes one element at a time
* Does not remember previous element
* Does not know next element
* Can be used only once
* Save memory (does not require more memory for processing large data)
* Values are computed on demand
* No need to store all values in memory
* Typical usage: streams, processing larger than memory files or data
* Functions (list, dict, tuple, frozenset, set, sum, all, any, etc) will evaluate generator instantly
* Iterable is a source of values
* Iterator is an object that tracks the progress of consuming those values
* Generator is an iterator whose values are produced lazily by executing a function or generator expression

```pycon



```

## Plain Function
* Plain function returns plain object
* Defined with `def` keyword
* Uses `return` keyword to return value

```pycon



```

## Generator Function
* Generator function returns generator object, which yields values one by one
* Defined with `def` keyword
* Uses `yield` keyword to return value

```pycon



```

## Yield vs. Return
* After `return` function stops
* After `yield` function pauses

```pycon



```

## Lazy Evaluation
* After `yield` function pauses
* Calling `next()` resumes function until next `yield`
* After last `yield` raises `StopIteration`

```pycon



```

## Instant Evaluation
* Using `list()` will evaluate generator instantly
* Functions (`list`, `tuple`, `set`,  `dict`, `sum`, `min`, `max`, `all`, `any`, etc) will evaluate generator instantly
* Generators/iterators can be used only once
* To use them again, we need to create new generator/iterator object

```pycon



```

## Iterate
* We can iterate over generator/iterator using `for` loop
* Example: `for result in run():`

```pycon



```

## Rationale

```pycon



```

## Inspect
* We can inspect if function is generator function using `inspect.isgeneratorfunction()`
* We can inspect if object is generator using `inspect.isgenerator()`

```pycon



```


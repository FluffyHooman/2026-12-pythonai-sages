---
url: https://python3.info/advanced/generator/yield.html
---

# Generator Yield
* `yield` keyword turns function into generator function

```pycon



```

## Problem
* Python do not execute code after function returns
* In order to return two values from the function you must use `tuple`

```pycon



```

## Solution

```pycon



```

## Call Generator
* Generators are called just like a regular function
* The rule with positional and keyword arguments are identical to regular functions

```pycon



```

## Result Object
* Calling a generator will return a `generator object`
* This object is an iterator

```pycon



```

## Evaluate Eagerly

```pycon



```

## Evaluate Lazily
* All generators implements `Iterator` protocol
* `Iterator` has `obj.__iter__()` method which enable use of `iter(obj)`
* `Iterator` has `obj.__next__()` method which enable use of `next(obj)`

```pycon



```

## Evaluate Loop

```pycon



```

## Evaluate Iterator

```pycon



```

## Execution
* There can be one or many `yield` keywords in a generator function
* Each `yield` keyword pauses the function and returns the value
* After last `yield` raises `StopIteration`

```pycon



```

## Yield from a Loop

```pycon



```

## Yields from Loops

```pycon



```

## Yield in a Zip Loop
* `firstnames()` - generator (a stream) returning firstnames
* `lastnames()` - generator (a stream) returning lastnames
* `for fname, lname in zip(firstnames(), lastnames())`

```pycon



```


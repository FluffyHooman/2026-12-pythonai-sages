---
url: https://python3.info/intermediate/iterator/range.html
---

# Iterator Range
* Return sequence of numbers
* It is not a generator
* Generator (lazy evaluated)
* `range([start], <stop>, [step])`
* optional `start`, inclusive, default: `0`
* required `stop`, exclusive,
* optional `step`, default: `1`

```pycon



```

## Problem

```pycon



```

## Solution

```pycon



```

## Lazy Evaluation

```pycon



```

## Instant Evaluation

```pycon



```

## Iteration

```pycon



```

## Negative Step

```pycon



```

## Rationale
* `for i in range(0, 9_999_999_999)` and then `if i == 3: break`
* Only 0, 1, 2 will be generated, not all 10 bilion numbers

```pycon



```

## Inspect
* `from inspect import isgeneratorfunction`
* `from inspect import isgenerator`

```pycon



```


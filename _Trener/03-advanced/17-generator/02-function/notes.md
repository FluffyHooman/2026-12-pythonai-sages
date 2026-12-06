---
url: https://python3.info/advanced/generator/function.html
---

# Generator Function
* Generator function returns generator object

```pycon



```

## Plain Function
* Plain function returns plain object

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

```pycon



```


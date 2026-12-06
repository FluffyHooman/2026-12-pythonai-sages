---
url: https://python3.info/basics/loop-for/about.html
---

# For About
* Iterating works for builtin sequences
* Works with: `str`, `bytes`, `list`, `tuple`, `set`, `dict`
* Naming Current Element: `letter`, `digit`, `number`, `user`, `color`, `sentence`

```pycon



```

## Problem

```pycon



```

## Solution

```pycon



```

## Iterating Str

```pycon



```

## Iterating Tuple

```pycon



```

## Iterating List

```pycon



```

## Iterating Set
* Set order depends on element `hash`
* Each time the result of the function will be different
* Use `sorted(DATA)` to get deterministic order

```pycon



```

## Iterating Dict
* By default iterating is over the keys
* More information in `For Dict`

```pycon



```

## Naming Current Element
* The longer the loop scope, the longer the variable name should be
* Avoid single-letter variables if scope is longer than one line
* Prefer locally meaningful name over generic names
* Good names: `letter`, `digit`, `number`, `user`, `color`, `sentence`
* Ok names (depends on the scope): `x`, `value`, `item`
* Bad names: `obj`, `element`, `e`, `v`
* Very bad names: `i` (by convention it is a loop counter)

```pycon



```

## How For-Loop Works Under the Hood
* Python `for` loop is more like `foreach` in other languages
* Python first converts the iterable into an iterator using `iter()`
* Then it calls `next()` on the iterator until `StopIteration` is raised
* The result of `next()` is assigned to the loop variable
* You can do something with the variable, then the next iteration starts

```pycon



```

## Note to the Programmers of Other Languages
* In programming we have multiple types of loops: `for`, `foreach`, `while`, `do while`, `until`, `loop`
* In Python we have two types of loops: `for`, `while`
* Python `for` loop is more like `foreach` in other languages
* Python `while` is more like `for` in other languages

```pycon



```

## Recap
* Iterating works for builtin sequences
* Works with: `str`, `bytes`, `list`, `tuple`, `set`, `dict`
* Naming Current Element: `letter`, `digit`, `number`, `user`, `color`, `sentence`

```pycon



```


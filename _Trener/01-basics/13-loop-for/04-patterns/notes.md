---
url: https://python3.info/basics/loop-for/patterns.html
---

# For Patterns
* Range - when you need a sequential number
* Range of Length - when you need: index
* Enumerate - when you need: index and element
* Zip - when you need elements at the same index from both A and B sequences

```pycon



```

## Range
* `range(stop)`
* `range(start, stop)`
* `range(start, stop, step)`
* Negative step means reverse order

```pycon



```

## Range of Length
* In most cases it is a bad practice
* This is a pattern taken from other languages and applied to Python
* In Python, we use `for` loop for doing that
* That's because Python `for` loop is a `foreach` loop
* Also `for x in range(len(...))` twice as slow as plain `for x in ...`

```pycon



```

## Enumerate
* Later you will learn builtin `enumerate()` function, which does that

```pycon



```

## Zip
* Later you will learn builtin `zip()` function, which does that

```pycon



```

## Recap
* Range - when you need a sequential number
* Range of Length - when you need: index
* Enumerate - when you need: index and element
* Zip - when you need elements at the same index from both A and B sequences

```pycon



```


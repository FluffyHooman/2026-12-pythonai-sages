---
url: https://python3.info/intermediate/iterator/zip.html
---

# Iterator Zip
* Combine two or more sequences
* Lazy evaluated
* `zip(*iterables, strict=False)`
* required `*iterables` - 1 or many sequences or iterator object
* Iterate over several iterables in parallel, producing tuples with an item from each one.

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

## Iteration

```pycon



```

## Unpacking

```pycon



```

## As List

```pycon



```

## As Dict

```pycon



```

## Many Iterables

```pycon



```

## Zip Shortest
* `zip()` adjusts to the shortest

```pycon



```

## Strict
* `zip(*iterables, strict=False)`
* Since Python 3.10: `PEP-618` -- Add Optional Length-Checking To zip [#pep618]_
* Source [#pydoczip]_

```pycon



```

## Zip Longest
* `from itertools import zip_longest`
* `zip_longest(*iterables, [fillvalue=None])`

```pycon



```

## Unzip
* Reverse operation of `zip()`
* Using the unpacking operator `*`
* `data = [('Alice', 'Apricot'), ('Bob', 'Blackthorn'), ('Carol', 'Corn')]`
* `firstnames, lastnames = zip(*data)`

```pycon



```

## Unzip Nested

```pycon



```


---
url: https://python3.info/basics/type-iterable/set.html
---

# Iterable Set
* Mutable - can add, remove, and modify items
* Sores only unique values
* Stores only **hashable** elements (int, float, bool, None, str, tuple)
* Set is unordered data structure and do not record element position or insertion
* Do not support getitem and slice
* Contains in `set` has `O(1)` average case complexity [#pywikiTimeComplexity]_

```pycon



```

## Define Empty
* `data = set()` - empty set
* No short syntax

```pycon



```

## Define With Elements
* `data = {1, 2, 3}` - set with values
* Define With One Element
* Define With Many Elements
* Comma after last element of a one element set is optional
* Brackets are required

```pycon



```

## Unique Values
* Sets store only unique values
* Compares by values, not types

```pycon



```

## Hashable
* Can store elements of any **hashable** types
* Hashable: `int`, `float`, `bool`, `None`, `str`, `tuple`
* Non-hashable: `list`, `set`, `dict`

```pycon



```

## Order
* `set()` does not hold the order of elements (like `tuple` and `list`)
* Set keeps order by `hash()` of elements
* `hash()` value during one interpreter session (or script run) will be the same
* `hash()` value changes each run of Python interpreter (or script)

```pycon



```

## Conversion
* `set()` converts argument to `set`

```pycon



```

## Deduplicate
* Converting to `set` will deduplicate items
* Works with `str`, `list`, `tuple`

```pycon



```

## Add
* `set.add()` - method
* Adds element to set
* Adds only unique values
* Adds only hashable values

```pycon



```

## Update
* `set.update()` - method
* Adds all elements from the sequence to the set
* Adds only unique values
* Adds only hashable values

```pycon



```

## Pop

```pycon



```

## Contains
* `in` - check if element is in `set`
* O(1) - constant complexity

```pycon



```

## Union
* Returns sum of elements from both sets
* `set.union()` - method
* `|` - operator

```pycon



```

## Union Update
* Adds to `a` all elements of `b`

```pycon



```

## Is Disjoint
* Check if sets have common elements
* Returns `True` or `False`
* `True` - if sets don't have common elements
* `False` - if sets have common elements
* `set.isdisjoint()` - method

```pycon



```

## Is Subset
* Check if `b` has all elements from `a`
* Returns `True` or `False`
* `True` - if `b` has all elements from `a`
* `False` - if `b` don't have element from `a`
* `set.issubset()` - method
* `<` - proper subset
* `<=` - subset

```pycon



```

## Is Superset
* Check if `a` has all elements from `b`
* `True` - if `a` has all elements from `b`
* `False` - if `a` don't have element from `b`
* `set.issuperset()` - method
* `>` - proper superset
* `>=` - superset

```pycon



```

## Difference
* Returns elements from `a` which are not in `b`
* `set.difference()` - method
* `-` - operator

```pycon



```

## Symmetric Difference
* Returns elements from `a` and `b`, but without common elements
* `set.symmetric_difference()` - method
* `^` - operator

```pycon



```

## Intersection
* Returns common element from in `a` and `b`
* `set.intersection()` - method
* `&` - operator

```pycon



```

## Cardinality
* Number of elements in set
* `len()` - function

```pycon



```

## Recap
* Iterable type
* Mutable - can add, remove, and modify items
* Sores only unique values
* Stores only **hashable** elements (int, float, bool, None, str, tuple)
* Set is unordered data structure and do not record element position or insertion
* Do not support getitem and slice
* Contains in `set` has `O(1)` average case complexity [#pywikiTimeComplexity]_
* Empty set can be defined as `data = set()`, there is no short syntax
* Brackets are always required, comma after last element is optional
* `set()` converts argument to `set` (also deduplicates items)
* `set.add()` - adds element to set, adds only unique and hashable values
* `set.update()` - adds all elements from the sequence to the set, adds only unique and hashable values
* `set.pop()` - gets and removes items
* `set.union()` or `|` - returns sum of elements from both sets
* `set.update()` or `|=` - adds to `a` all elements of `b`
* `set.isdisjoint()` - check if sets have common elements, returns `True` or `False`
* `set.issubset()` or `<` or `<=` - check if `b` has all elements from `a`, returns `True` or `False`
* `set.issuperset()` or `>` or `>=` - check if `a` has all elements from `b`, returns `True` or `False`
* `set.difference()` or `-` - returns elements from `a` which are not in `b`
* `set.symmetric_difference()` or `^` - returns elements from `a` and `b`, but without common elements
* `set.intersection()` or `&` - returns common element from in `a` and `b`
* `len()` - number of elements in set
* `in` - check if element is in `set`, O(1) - constant complexity

```pycon



```


---
url: https://python3.info/basics/type-iterable/tuple.html
---

# Iterable Tuple
* Immutable - you cannot add, modify or remove items
* Stores elements of any type

```pycon



```

## Define Empty
* You can define empty `tuple` in two ways: `data = ()` or `data = tuple()`
* `data = ()` is faster

```pycon



```

## Define With Elements
* Can store elements of any type
* `data = (1, 2.0, 'three')` - tuple with values

```pycon



```

## Trailing Comma
* Single element `tuple` require comma at the end
* Multi element `tuple` does not require comma at the end

```pycon



```

## Optional Brackets

```pycon



```

## Conversion
* `tuple()` - will convert its argument to `tuple`
* Takes one iterable as an argument
* Multiple arguments are not allowed

```pycon



```

## Count
* `tuple.count()` - number of occurrences of value

```pycon



```

## Index
* `tuple.index()` - position at which something is in the tuple
* Note, that Python start counting at zero (zero based indexing)
* Raises `ValueError` if the value is not present

```pycon



```

## Sorted
* `sorted()` - return a new list containing all items from the iterable in ascending order
* Note, that the result will be a `list`, so we need to type cast
* Reverse flag can be set to request the result in descending order
* You can also specify a custom key function using the `key` argument

```pycon



```

## Contains
* `in` - check if element is in `tuple`
* O(n) - linear complexity

```pycon



```

## Length
* `len()` - Return the number of items in a container

```pycon



```

## Sum
* `sum()` - Sum of elements

```pycon



```

## Min, Max
* `min()` - Minimal value
* `max()` - Maximal value
* Works with numeric and string values
* You can also specify a custom key function using the `key` argument

```pycon



```

## Recap
* Iterable type
* Immutable - you cannot add, modify or remove items
* Stores elements of any type
* Fast and memory efficient
* Empty tuple can be defined as `data = tuple()` or `data = ()` (faster, preferred)
* Trailing comma is optional for multi element tuple, but required for single element tuple
* Brackets are optional, but it's a good practice to always write them
* `... in tuple` - check if object is in `tuple`
* `tuple.index()` - position at which something is in the tuple
* `tuple.count()` - number of occurrences of value
* `sorted()` - returns a new list in ascending order
* `min()` - returns the minimal value
* `max()` - returns the maximal value
* `len()` - returns the number of items in a container
* `sum()` - returns the sum of elements

```pycon



```


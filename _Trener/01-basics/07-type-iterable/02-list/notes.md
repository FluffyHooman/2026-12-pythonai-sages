---
url: https://python3.info/basics/type-iterable/list.html
---

# Iterable List
* Iterable type
* Mutable - you can add, modify and remove items
* Stores elements of any type

```pycon



```

## Define Empty
* You can define empty `list` in two ways: `data = []` or `data = list()`
* `data = []` is faster

```pycon



```

## Define With Elements
* Can store elements of any types
* Single element `list` does not require comma at the end
* `data = [1,]` - list

```pycon



```

## Conversion
* `list()` converts argument to `list`
* Takes one iterable as an argument
* Multiple arguments are not allowed

```pycon



```

## Count
* `list.count()` - number of occurrences of value

```pycon



```

## Index
* `list.index()` - position at which something is in the list
* Note, that Python start counting at zero (zero based indexing)
* Raises `ValueError` if the value is not present

```pycon



```

## Append
* `list.append()` - adds one element at the end of a `list`
* `O(1)` complexity

```pycon



```

## Extend
* `list.extend()` - adds many elements at the end of a `list`
* `O(1)` complexity

```pycon



```

## Insert
* `list.insert(idx, object)` - insert object at specific position
* Shift other elements by one
* `O(n)` complexity

```pycon



```

## Pop
* `list.pop()`
* Can take position
* If position is not given, pops last element
* Returns element

```pycon



```

## Remove
* `list.remove(obj)`
* returns `None`

```pycon



```

## Clear
* `list.clear()`

```pycon



```

## Reverse
* `list.reverse()`

```pycon



```

## Sort
* `sorted()` - returns new sorted list, but does not modify the original
* `list.sort()` - sorts list and returns `None`

```pycon



```

## Add
* `list + list` - add

```pycon



```

## Increment Add
* `list += list` - increment add

```pycon



```

## Contains
* `in` - check if element is in `list`
* O(n) - linear complexity

```pycon



```

## Built-in Functions
* `min()` - Minimal value
* `max()` - Maximal value
* `sum()` - Sum of elements
* `len()` - Length of a list

```pycon



```

## Shallow Copy vs. Deep Copy
* Shallow Copy (by reference) - identifiers are pointing to the same object in memory
* Deep Copy - identifiers are pointing to distinct objects
* Shallow Copy is faster and requires less memory (no duplicated objects)
* Deep Copy is slower and requires twice sa much memory, but is safe for modification

```pycon



```

## Recap
* Iterable type
* Mutable - you can add, modify and remove items
* Stores elements of any type
* Extensible - can add elements at the end
* Empty list can be defined as `data = list()` or `data = []` (faster, preferred)
* `list()` - converts argument to `list`
* `list.count()` - number of occurrences of value
* `list.index()` - position at which something is in the list
* `list.append()` - adds one element at the end of a `list`
* `list.extend()` - adds many elements at the end of a `list`
* `list.insert(idx, object)` - insert object at specific position
* `list.pop()` - removes and returns last element or element at specific position
* `list.remove(obj)` - removes first occurrence of value
* `list.clear()` - removes all elements
* `list.reverse()` - reverses list
* `list.sort()` - sorts list and returns `None`
* `sorted()` - returns new sorted list, but does not modify the original
* `list + list` - add
* `list += list` - increment add
* `... in list` - check if object is in `list`
* `min()` - returns the minimal value
* `max()` - returns the maximal value
* `len()` - returns the number of items in a container
* `sum()` - returns the sum of elements
* Shallow Copy (by reference) - identifiers are pointing to the same object in memory
* Deep Copy - identifiers are pointing to distinct objects

```pycon



```


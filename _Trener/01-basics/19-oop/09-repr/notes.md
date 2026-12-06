---
url: https://python3.info/basics/oop/repr.html
---

# OOP Repr
* `repr(obj)` - object representation
* Dedicated for developers
* Calling function `repr(obj)` calls `obj.__repr__()`
* Method `obj.__repr__()` must return `str`
* Copy-paste for creating object with the same values
* Useful for debugging
* Printing `list` will call `__repr__()` method on each element

```pycon



```

## Problem
* Object without `__repr__()` method overloaded prints their memory address

```pycon



```

## Solution
* Objects can verbose print if `__repr__()` method is present

```pycon



```


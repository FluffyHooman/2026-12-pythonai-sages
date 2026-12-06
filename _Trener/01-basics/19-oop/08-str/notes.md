---
url: https://python3.info/basics/oop/str.html
---

# OOP Str
* * `str(obj)` - object stringification
* Dedicated for end-users
* Calling function `print(obj)` calls `str(obj)`
* Calling function `str(obj)` calls `obj.__str__()`
* Calling `f'{obj}'` calls `obj.__str__()`
* Calling `f'{obj!s}'` calls `obj.__str__()`
* Method `obj.__str__()` must return `str`

```pycon



```

## Problem
* Object without `__str__()` method overloaded prints their memory address

```pycon



```

## Solution
* Objects can verbose print if `__str__()` method is present:

```pycon



```


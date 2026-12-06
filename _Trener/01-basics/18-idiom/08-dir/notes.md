---
url: https://python3.info/basics/idiom/dir.html
---

# Idiom Dir
* `dir([object])`
* If called without an argument, return the names in the current scope
* Else, return an alphabetized list of names comprising (some of) the attributes of the given object, and of attributes reachable from it

```pycon



```

## Class

```pycon



```

## Instance

```pycon



```

## Dir vs Vars
* Function `vars()` returns variables only
* Function `dir()` returns variables and methods

```pycon



```

## Public Attributes

```pycon



```

## Public Variables
* `for name in dir(alice)`
* `if not name.startswith('_')`
* `if name in vars(alice)`

```pycon



```

## Public Methods
* `for name in dir(alice)`
* `if not name.startswith('_')`
* `if name not in vars(alice)`

```pycon



```


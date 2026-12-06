---
url: https://python3.info/basics/type-string/check.html
---

# String Check
* `str` is immutable
* `str` methods create a new modified `str`

```pycon



```

## Startswith, Endswith
* `str.startswith()` - return `True` if `str` starts with the specified prefix, `False` otherwise
* `str.endswith()` - return `True` if `str` ends with the specified suffix, `False` otherwise
* optional `start`, test `str` beginning at that position
* optional `end`, stop comparing `str` at that position
* prefix/suffix can also be a tuple of strings to try

```pycon



```

## Is Whitespace
* `str.isspace()` - Is whitespace
* Whitespace characters: space (` `), newline (`\n`), tab (`\t`)

```pycon



```

## Is Alphabet Characters
* `str.isalpha()`

```pycon



```

## Is Numeric
* `str.isdecimal()`
* `str.isdigit()`
* `str.isnumeric()`
* `str.isalnum()`
* https://docs.python.org/library/stdtypes.html#str.isdecimal
* https://docs.python.org/library/stdtypes.html#str.isdigit
* https://docs.python.org/library/stdtypes.html#str.isnumeric
* https://docs.python.org/library/stdtypes.html#str.isalnum

```pycon



```

## Find Sub-String Position
* `str.find()` - Finds position of a letter in text
* Case sensitive
* Computers start counting from 0
* Returns `-1` if not found

```pycon



```

## Count Occurrences
* `str.count()`
* returns 0 if not found

```pycon



```


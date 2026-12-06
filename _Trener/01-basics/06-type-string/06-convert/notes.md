---
url: https://python3.info/basics/type-string/convert.html
---

# String Convert

```pycon



```

## Split by Character
* `str.split()` - Split by given character
* `str.split(sep, maxsplit=3)` - split by max number of splits
* No argument - any number of whitespaces

```pycon



```

## Split by Space
* `str.split()` - Split by given character
* `str.split(sep, maxsplit=3)` - split by max number of splits
* Whitespace characters: space (` `), newline (`\n`), tab (`\t`)

```pycon



```

## Split by Line
* `str.splitlines()` - split by newline character, don't leave empty lines at the end
* `str.split('\n')` - will leave empty string if newline is a the end of str

```pycon



```

## Join by Character
* [#PyDocStrJoin]_
* `str.join(sep, sequence)` - concatenate sequence using separator
* Note, this is a method of a `str`, not `tuple.join()` or `list.join()`

```pycon



```


---
url: https://python3.info/basics/type-string/str.html
---

# String Str
* Iterable type
* `str` is a sequence of characters

```pycon



```

## Syntax
* Str can have any length: zero, one or many characters (including spaces, etc.)

```pycon



```

## Quotes or Apostrophes
* Both quotes (`"`) and apostrophes (`'`) works the same
* Choose one style and keep consistency in code
* Python console prefers single quote (`'`) character
* It matters for `doctest`, which compares two outputs character by character

```pycon



```

## Newline and Tab
* `\n` - New line (ENTER)
* `\t` - Horizontal Tab (TAB)

```pycon



```

## Multiline Strings
* `"""` - three quotes
* `'''` - three apostrophes

```pycon



```

## Escape Characters
* `\'` - Single quote `'` (escape in single quoted strings)
* `\"` - Double quote `"` (escape in double quoted strings)
* `\\` - Backslash `\` (to indicate, that this is not escape char)
* More information in `Builtin Printing`
* https://en.wikipedia.org/wiki/List_of_Unicode_characters

```pycon



```

## Conversion
* Builtin function `str()` converts argument to `str`

```pycon



```

## Unicode
* `\U` - UTF-32 character codepoint (8 hex digits), example: `\U0001F600`
* `\u` - UTF-16 character codepoint (4 hex digits), example: `\uF600`
* Codepoint notation `U+1F600` is the same as `\U0001F600` in Python
* You can use either codepoint `\U0001F600` or emoji 😀 in your source code
* More information in `Intermediate -> Encoding -> Unicode`

```pycon



```

## Contains
* `in` checks whether value is in sequence
* `not in` checks whether value is not in sequence
* It could be a letter or a substring (multiple letters)
* Case sensitive
* O(n) - contains in `str`

```pycon



```

## Recap
* `str` is a sequence of characters
* Both quotes (`"`) and apostrophes (`'`) works the same
* Choose one style and keep consistency in code
* Python console prefers single quote (`'`) character
* Builtin function `str()` converts argument to `str`
* `\n` - New line (ENTER)
* `\t` - Horizontal Tab (TAB)
* `\'` - Single quote `'` (escape in single quoted strings)
* `\"` - Double quote `"` (escape in double quoted strings)
* `\\` - Backslash `\` (to indicate, that this is not escape char)

```pycon



```


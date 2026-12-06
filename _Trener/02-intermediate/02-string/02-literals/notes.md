---
url: https://python3.info/intermediate/string/literals.html
---

# String Literals
* `f'...'` - Format String
* `r'...'` - Raw String
* `u'...'` - Unicode String
* `b'...'` - Byte String

```pycon



```

## Format String
* f-string
* String interpolation (variable substitution)
* Since Python 3.6
* Used for `str` concatenation

```pycon



```

## Raw String
* Escape characters does not matter

```pycon



```

## Unicode Literal
* In Python 3 `str` is Unicode
* In Python 2 `str` is Bytes
* In Python 3 `u'...'` is only for compatibility with Python 2

```pycon



```

## Bytes Literal
* Used while reading from low level devices and drivers
* Used in sockets and HTTP connections
* `bytes` is a sequence of octets (integers between 0 and 255)
* `bytes.decode()` - converts `bytes` to `str` (using UTF-8 encoding)
* `str.encode()` converts `str` to `bytes` (using UTF-8 encoding)

```pycon



```

## Template Strings
* Since Python 3.14
* https://docs.python.org/id/3/library/string.templatelib.html
* More information in `Advanced Syntax: T-String <../syntax/t-string.html>`_

```pycon



```

## Multiple letters
* You can combine multiple letters
* For example, `fr'...'` is a format string and raw string
* Order does not matter, ie: `rf'...'` is the same as `fr'...'`
* Not all combinations are possible, for example `ub'...'` is not allowed and will raise a `SyntaxError`

```pycon



```

## Lowercase vs Uppercase
* Python does not differentiate between those two
* Works exactly the same
* VS Code thinks `r'...'` is a regex and `R'...'` is a raw string

```pycon



```

## Recap
* `f'...'` - f-string - Format String (variable substitution)
* `r'...'` - r-string - Raw String (escape characters does not matter)
* `u'...'` - u-string - Unicode String (for compatibility with Python 2)
* `b'...'` - b-string - Byte String (low level and network communication)
* `bytes.decode()` - converts `bytes` to `str` (using UTF-8 encoding)
* `str.encode()` converts `str` to `bytes` (using UTF-8 encoding)

```pycon



```


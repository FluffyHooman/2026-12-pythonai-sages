---
url: https://python3.info/intermediate/tomllib/strings.html
---

# TOML Strings

```pycon



```

## String
* TOML's `string` is Python's `str`
* Despite TOML's `string` being a Unicode string, it is not possible to include a literal newline (`\n`) in a TOML string.
* `\b` - backspace (U+0008)
* `\t` - tab (U+0009)
* `\n` - linefeed (U+000A)
* `\f` - form feed (U+000C)
* `\r` - carriage return (U+000D)
* `\e` - escape (U+001B)
* `\"` - quote (U+0022)
* `\\` - backslash (U+005C)
* `\xHH` - unicode (U+00HH)
* `\uHHHH` - unicode (U+HHHH)
* `\UHHHHHHHH` - unicode (U+HHHHHHHH)

```pycon



```

## Multiline String
* TOML's `multiline string` is Python's `str`

```pycon



```

## Literal String
* TOML's `literal string` is Python's `str`
* Similar to Python's raw strings: `r"..."` or `r'...'`

```pycon



```

## Multiline Literal String

```pycon



```


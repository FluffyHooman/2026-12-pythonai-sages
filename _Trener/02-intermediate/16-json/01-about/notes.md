---
url: https://python3.info/intermediate/json/about.html
---

# JSON About
* JavaScript Object Notation
* The most popular format for data exchange
* JSON format is similar to `dict` notation in Python

```pycon



```

## History
* 1991 - Tim Berners-Lee creates first HTML website
* 1993 - Tim Berners-Lee publishes HTML specification
* 1995 - Brendan Eich creates JavaScript
* 1996 - Microsoft creates `iframe` html tag in Internet Explorer
* 1998 - Microsoft creates `XMLHttpRequest` in Outlook Web Access
* 2001 - Douglas Crockford creates JSON format
* 2004 - Google uses `XMLHttpRequest` in `Gmail`
* 2005 - Yahoo uses JSON in its web services
* 2005 - Jesse James Garrett coins term `AJAX`
* 2006 - W3C publishes `XMLHttpRequest` specification
* 2013 - ECMA standardizes JSON as `ECMA-404`
* 2017 - ISO standardizes JSON as `ISO/IEC 21778:2017`

```pycon



```

## Int
* Works the same way as in Python
* Python: 1
* JSON: "1"

```pycon



```

## Float
* Works the same way as in Python
* Python: 2.0
* JSON: "2.0"

```pycon



```

## Bool
* Instead of `True` there is `true` (lowercase)
* Instead of `False` there is `false` (lowercase)
* Python: True
* JSON: "true"

```pycon



```

## None
* Instead of `None` there is `null`
* Python: None
* JSON: "null"

```pycon



```

## Str
* Fields are always enclosed only by double quote `"` character
* Python: 'Alice' or "Alice"
* JSON: "Alice"

```pycon



```

## List
* `list` is known as `array` (despite the same syntax)
* Works the same way as in Python
* Coma `,` is not allowed after the last element in list or object
* Python: [1, 2, 3]
* JSON: "[1, 2, 3]"

```pycon



```

## Tuple
* JSON has no `tuple`
* Object of type `tuple` will serialize as `list`
* Coma `,` is not allowed after the last element in list or object
* Python: (1, 2, 3)
* JSON: "[1, 2, 3]"

```pycon



```

## Dict
* `dict` is known as `object` (despite the same syntax)
* Works the same way as in Python
* Coma `,` is not allowed after the last element in list or object
* Python: {'firstname': 'Alice', 'lastname': 'Apricot'}
* JSON: "{"firstname": "Alice", "lastname": "Apricot"}"

```pycon



```

## Identifiers
* `camelCase` is convention, although `snake_case` is also valid
* Fields are always enclosed only by double quote `"` character
* Python: "is_admin"
* JSON: "isAdmin"

```pycon



```

## Unicode
* Unicode characters are stored as unicode entities (`"cze\\u015b\\u0107"`)
* https://en.wikipedia.org/wiki/JSON#Character_encoding
* Python: 'cześć'
* JSON: "cze\\u015b\\u0107"

```pycon



```

## JSON or Python?

```pycon



```

## Pretty Printing JSON
* JSON can be minified to save space for network transmission
* Minified JSON is not human readable
* Since Python 3.14 - use `python -m json` to prettify (humanize) output
* Before Python 3.14 - use `python -m json.tool` to prettify (humanize) output
* `python -m json.tool` is deprecated in favor of `python -m json`
* Since Python 3.14 - `python -m json` has colorized output

```pycon



```

## Validate JSON
* `json.tool` checks JSON syntax validity
* Example: `echo '{"firstname": "Alice", "lastname": "Apricot",}' |python -m json`

```pycon



```


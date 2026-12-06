---
url: https://python3.info/advanced/syntax/t-string.html
---

# Syntax T-String
* New string literal prefix: `t'...'`
* Stands for Template String
* Similar to f-strings (formatted string literals)
* Uses `string.templatelib` module
* Since Python 3.14

```pycon



```

## Recap
* `value` - the value of the expression
* `expression` - text found inside the curly brackets (`{` and `}`), including any whitespace, excluding the curly brackets themselves, and ending before the first `!`, `:`, or `=` if any is present
* `conversion` - `a`, `r`, `s` or `None`, depending on whether a conversion flag was present, ie. `"Hello {user!r}"`
* `format_spec` - the format specifier, ie. `"Hello {value:.2f}"` or `"Hello {value:myfspec}"`

```pycon



```

## Problem
* The following code constructs a SQL query using f-strings
* However, it does not provide a way to analyze the structure of the query
* It poses security risks (SQL injection) if user inputs are not sanitized

```pycon



```

## Solution
* Use t-strings to create a template representation of the SQL query
* This allows for safer handling and analysis of the query structure

```pycon



```

## Rationale

```pycon



```

## Further Reading
* https://docs.python.org/id/3/library/string.templatelib.html#string.templatelib.Interpolation

```pycon



```


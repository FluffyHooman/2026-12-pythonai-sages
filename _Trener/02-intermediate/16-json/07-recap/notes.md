---
url: https://python3.info/intermediate/json/recap.html
---

# JSON Recap
* JavaScript Object Notation
* The most popular format for data exchange
* JSON format is similar to `dict` notation in Python
* Fields are always enclosed only by double quote `"` character
* Instead of `True` there is `true` (lowercase)
* Instead of `False` there is `false` (lowercase)
* Instead of `None` there is `null`
* `list` is known as `array` (despite the same syntax)
* JSON has no `tuple` or `set`
* Coma `,` is not allowed after the last element in list or object
* Object of type `tuple` will serialize as `list`
* Object of type `set` is not JSON serializable
* `dict` is known as `object` (despite the same syntax)
* Coma `,` is not allowed after the last element in list or object
* `camelCase` is convention, although `snake_case` is also valid
* Fields are always enclosed only by double quote `"` character
* Unicode characters are stored as unicode entities (`"cze\\u015b\\u0107"`)
* JSON can be minified to save space for network transmission
* Minified JSON is not human readable
* Use `python -m json.tool` to prettify (humanize) output

```pycon



```


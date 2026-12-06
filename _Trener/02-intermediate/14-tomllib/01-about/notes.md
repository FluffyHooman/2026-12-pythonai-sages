---
url: https://python3.info/intermediate/tomllib/about.html
---

# TOML About

```pycon



```

## From String

```pycon



```

## From File

```pycon



```

## To File and To String
* Not implemented in the standard library as of Python 3.15
* Third-party libraries: `tomli-w`, `tomlkit`

```pycon



```

## Conversion Table
* TOML's `integer` is Python's `int`
* TOML's `float` is Python's `float`
* TOML's `boolean` is Python's `bool`
* TOML's `string` is Python's `str`
* TOML's `offset datetime` is Python's `datetime.datetime` (`tzinfo` attribute set to an instance of `datetime.timezone`)
* TOML's `local datetime` is Python's `datetime.datetime` (`tzinfo` attribute set to `None`)
* TOML's `local date` is Python's `datetime.date`
* TOML's `local time` is Python's `datetime.time`
* TOML's `table` is Python's `dict`
* TOML's `inline table` is Python's `dict`
* TOML's `array` is Python's `list`
* TOML's `array of tables` is Python's `list of dicts`

```pycon



```


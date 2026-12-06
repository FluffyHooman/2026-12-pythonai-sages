---
url: https://python3.info/pandas/introduction/setoption.html
---

# Introduction Options
* https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.set_option.html

```pycon



```

## Usage
* `pd.set_option('display.max_columns', 50)`
* `pd.set_option('display.max_rows', 200)`
* `pd.set_option('display.width', 500)`
* Limited vs Unlimited (`None`) display output

```pycon



```

## Memory Usage
* `pd.set_option('display.memory_usage', 'deep')`
* `display.memory_usage`: `bool`, `str` or `None`
* This specifies if the memory usage of a DataFrame should be displayed when `df.info()` is called.
* Valid values `True`, `False`, `'deep'`
* Default: `True`

```pycon



```

## Precision
* `pd.set_option('display.precision', 4)`
* `display.precision`: `int`
* Floating point output precision in terms of number of places after the decimal
* For regular formatting as well as scientific notation
* Default: `6`

```pycon



```

## Context Manager
* `with pd.option_context('display.max_rows', 100)`

```pycon



```


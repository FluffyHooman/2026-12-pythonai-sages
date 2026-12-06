---
url: https://python3.info/pandas/series/na.html
---

# Series NA
* https://pandas.pydata.org/pandas-docs/stable/user_guide/missing_data.html
* https://pandas.pydata.org/pandas-docs/stable/user_guide/missing_data.html#missing-data-na
* Experimental: the behaviour of pd.NA can still change without warning.
* `None`
* `float('nan')`
* `np.nan`
* `pd.NA`

```pycon



```

## Rationale
* How to represent missing data in a Series?
* Using `0` or `-1` is not a good idea, because it influences the result of computations.
* You can use `None`, `float('nan')`, `np.nan` or `pd.NA` to represent missing data in a Series.
* `age = pd.Series([10, 20, 30, 0])`
* `age = pd.Series([10, 20, 30, -1])`
* `age = pd.Series([10, 20, 30, None])`
* `age = pd.Series([10, 20, 30, float('nan')])`
* `age = pd.Series([10, 20, 30, pd.NA])`
* `age = pd.Series([10, 20, 30, np.nan])`
* Recommendation: use `None` in Python data and `pd.NA` in Pandas data.

```pycon



```

## Repr

```pycon



```

## Fillna
* `pd.Series.fillna(value)` -  Fill missing values with a specified value or method.
* `pd.Series.fillna(value, limit)` - Fill missing values up to a specified limit.

```pycon



```

## Isna
* `pd.Series.isna()` - Detect missing values. Returns a boolean same-sized object indicating if the values are NA. Missing values gets mapped to True values. Everything else gets mapped to False values. `NaN`, `None`, and `pd.NA` are considered missing values.

```pycon



```

## Notna
* `pd.Series.notna()` - Detect non-missing values. Returns a boolean same-sized object indicating if the values are not NA. Non-missing values gets mapped to True values. Missing values gets mapped to False values. `NaN`, `None`, and `pd.NA` are considered missing values.

```pycon



```

## Dropna
* `pd.Series.dropna()` - Return a new Series with missing values removed.

```pycon



```

## Boolean Value

```pycon



```

## Type

```pycon



```

## Comparison

```pycon



```

## Identity

```pycon



```

## Check
* Negated `~` versions of all above methods

```pycon



```

## Select
* `s.isnull()` and `s.notnull()`
* `s.isna()` and `s.notna()`
* Negated `~` versions of all above methods

```pycon



```

## Update
* Works with `inplace=True` parameter.

```pycon



```

## Drop

```pycon



```

## Conversion
* If you have a `DataFrame` or `Series` using traditional types that have

```pycon



```


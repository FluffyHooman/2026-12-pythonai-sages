---
url: https://python3.info/pandas/series/create.html
---

# Series Create

```pycon



```

## From Ordered Sequences
* `list`
* `tuple`

```pycon



```

## From Unordered Sequences
* `set`
* `frozenset`
* Not possible

```pycon



```

## From Python range
* `range(start, stop, step)`

```pycon



```

## From Numpy ``ndarray``
* `np.arange(start, stop, step)`

```pycon



```

## From List of Timestamps
* `pd.Timestamp(year, month, day)`
* `pd.Timestamp(str)`
* `pd.Timestamp(str, tz=timezone)`
* More information in `Date and Time Types`

```pycon



```

## From Date Range
* `pd.date_range(start, end, freq)`
* `pd.date_range(start, freq, periods)`
* More information in `Date and Time Types`

```pycon



```


---
url: https://python3.info/pandas/introduction/types.html
---

# Introduction Types

```pycon



```

## pd.Series
* 1-dimensional data structure similar to `ndarray`
* Has index
* Can have name

```pycon



```

## pd.DataFrame
* 2-dimensional object
* All columns share the same index
* List of `Series`
* Each column must have name
* Operations can be executed on columns or rows

```pycon



```

## pd.Timestamp
* `pd.Timestamp('2000-01-01')`
* `pd.Timestamp('2000-01-01', unit='s', tz='Europe/Warsaw')`

```pycon



```

## pd.Timedelta
* `pd.Timedelta('4 days 20 hours 15 minutes')`

```pycon



```

## pd.DateOffset

```pycon



```

## pd.NA

```pycon



```

## pd.Interval

```pycon



```

## pd.Categorical
* Limited, fixed set of values
* `groups = pd.Categorical(['users', 'staff', 'admins'])`

```pycon



```


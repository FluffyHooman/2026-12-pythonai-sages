---
url: https://python3.info/pandas/dataframe/index.html
---

# DataFrame Index
* `DataFrame.index`
* `pd.DataFrame(index=...)`
* Range Index
* Index
* Object Index
* Datetime Index
* Timedelta Index
* Period Index
* Interval Index
* Categorical Index
* Multi Index

```pycon



```

## Range Index
* `pd.DataFrame(index=range(n))` - create DataFrame with range index
* Default behavior if index is not specified

```pycon



```

## Integer Index
* `df = pd.DataFrame(index=[-1, 0, 1])` - create DataFrame with `int64` index

```pycon



```

## Str Index
* `df = pd.DataFrame(index=['a', 'b', 'c'])` - create DataFrame with `str` index

```pycon



```

## Datetime Index
* `pd.date_range(start, periods, freq)` - create datetime index

```pycon



```

## Multi Index
* `pd.MultiIndex.from_tuples(tuples)` - create multi index from tuples

```pycon



```

## Set Index
* `df.set_index(column)` - set index to column

```pycon



```


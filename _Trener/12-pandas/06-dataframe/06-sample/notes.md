---
url: https://python3.info/pandas/dataframe/sample.html
---

# DataFrame Sample
* `.sample(n=5)`
* `.sample(n=5, replace=True)`
* `.sample(frac=.5)`
* `.sample(frac=1/2)`
* `.head(n=5)`
* `.tail(n=5)`
* `.reset_index(drop=True)`

```pycon



```

## Head
* `DataFrame.head(n)` - return first `n` rows

```pycon



```

## Tail
* `DataFrame.tail(n)` - return last `n` rows

```pycon



```

## Sample
* `DataFrame.sample(n)` - return `n` random rows
* `DataFrame.sample(frac)` - return fraction of random rows
* `DataFrame.sample(n|frac, replace=True)` - return `n` random rows with replacement
* https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html
* 100% == 1.0 or 1
* 50% == 0.5 or 1/2
* 25% == 0.25 or 1/4
* 10% == 0.1 or 1/10
* 5% == 0.05 or 1/20
* 1% == 0.01 or 1/100

```pycon



```

## Reset Index
* `DataFrame.reset_index(drop=True)` - reset index to default integer index

```pycon



```


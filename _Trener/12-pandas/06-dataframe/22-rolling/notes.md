---
url: https://python3.info/pandas/dataframe/rolling.html
---

# DataFrame Rolling
* `.resample(freq)`
* `.rolling(window=10)`
* `.shift(periods=1, freq="D")`
* `.diff()`

```pycon



```

## Rolling
* Compute rolling statistics
* `Series.rolling(window=10)`
* `DataFrame.rolling(window=10)`

```pycon



```

## Resample
* Resample time-series data to a different frequency
* `Series.resample(freq)`
* `DataFrame.resample(freq)`

```pycon



```

## Shift
* Subtract DataFrame object from other shifted by index
* `DataFrame.shift(periods=1, freq="D")`
* `Series.shift(periods=1, freq="D")`

```pycon



```

## Diff
* Subtract next row from the previous
* `DataFrame.diff(periods=1)`
* `Series.diff(periods=1)`

```pycon



```


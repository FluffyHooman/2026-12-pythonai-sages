---
url: https://python3.info/pandas/dataframe/loc.html
---

# DataFrame Loc
* `.loc[]` - uses fancy indexing, start and stop are included!!
* `.iloc[]` - only index numbers, behaves like Python slices

```pycon



```

## One Row
* `df.loc[index]` - returns row for given label

```pycon



```

## Many Rows
* `df.loc[[index1, index2, ...]]` - returns rows for given labels

```pycon



```

## Slice of Rows
* `df.loc[start:stop]` - both start and stop are included
* `df.loc[start:stop:step]` - both start and stop are included, step is applied

```pycon



```

## One Column
* `df.loc[:, column]` - returns column for given label

```pycon



```

## Many Columns
* `df.loc[:, [column1, column2, ...]]` - returns columns for given labels

```pycon



```

## Slice of Columns
* `df.loc[:, start:stop]` - both start and stop are included
* `df.loc[:, start:stop:step]` - both start and stop are included, step is applied

```pycon



```

## Fancy Indexing
* Return row for given index is `True`

```pycon



```

## Callable

```pycon



```

## Updating Result

```pycon



```

## Updating Row

```pycon



```

## Updating Column

```pycon



```


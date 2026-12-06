---
url: https://python3.info/pandas/dataframe/indexing.html
---

# DataFrame Indexing
* `~` - logical not
* `&` - logical and
* `|` - logical or
* `^` - logical xor

```pycon



```

## Mask
* `df.column` - select a column
* `df['column']` - select a column
* `df.loc[:, 'column']` - select a column

```pycon



```

## Query
* `mask = df['firstname'] == 'Alice'` - create a query
* `df.loc[mask]` - select rows where column is less than value

```pycon



```

## Logical NOT
* `~mask` - logically invert the mask

```pycon



```

## Logical AND
* In first and in second query

```pycon



```

## Logical OR
* In first or in second query

```pycon



```

## Logical XOR
* In first or in second, but not in both queries

```pycon



```


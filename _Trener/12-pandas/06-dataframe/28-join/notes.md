---
url: https://python3.info/pandas/dataframe/join.html
---

# DataFrame Join
* `pd.concat()`
* `.merge()`
* `.join()`
* `.melt()` - stack columns

```pycon



```

## Concatenate
* Useful for merging data from two files or datasources

```pycon



```

## Join
* Join columns of another DataFrame.
* Join columns with other DataFrame either on index or on a key column.
* Efficiently join multiple DataFrame objects by index at once by passing a list.
* `rfuffix` - If two columns has the same name, add suffix to right
* `lfuffix` - If two columns has the same name, add suffix to left
* https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.join.html

```pycon



```

## Merge
* Merge DataFrame or named Series objects with a database-style join.
* The join is done on columns or indexes.
* If joining columns on columns, the DataFrame indexes will be ignored.
* Otherwise if joining indexes on indexes or indexes on a column or columns, the index will be passed on.

```pycon



```


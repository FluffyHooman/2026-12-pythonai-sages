---
url: https://python3.info/pandas/dataframe/mapping.html
---

# DataFrame Mapping
* `DataFrame.map()` - Map values of Series according to input mapping or function
* `DataFrame.apply()` - Apply a function along an axis of the DataFrame
* `DataFrame.pipe()` - Apply chainable functions that expect Series or DataFrames

```pycon



```

## Map
* Works only on Series
* Argument: `dict`, `Series`, or `Callable`
* Works element-wise on a Series
* Operate on one element at time
* When passed a dictionary/Series will map elements based on the keys in that dictionary/Series, missing values will be recorded as `NaN` in the output
* Is optimised for elementwise mappings and transformation
* Operations that involve dictionaries or Series will enable pandas to use faster code paths for better performance [#stackoverflowMapApplyApplyMap]_

```pycon



```

## Apply
* Works on both Series and DataFrame
* Argument: `Callable`
* On Series: operate on one element at time
* On DataFrame: elementwise but also row / column basis
* Suited to more complex operations and aggregation
* The behaviour and return value depends on the function
* Returns a scalar for aggregating operations, Series otherwise. Similarly for `DataFrame.apply`
* Has fastpaths when called with certain NumPy functions such as `mean`, `sum`, etc. [#stackoverflowMapApplyApplyMap]_

```pycon



```

## Differentiation
* `DataFrame.map` - Element-wise, operates on one element at time
* `DataFrame.apply` Works on a row / column basis, operates on entire rows or columns at a time

```pycon



```


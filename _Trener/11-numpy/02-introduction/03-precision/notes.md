---
url: https://python3.info/numpy/introduction/precision.html
---

# About Precision

```pycon



```

## IEEE 754 Standard

```pycon



```

## Solutions
* Round values to 4 decimal places (generally acceptable)
* Store values as `int`, do operation and then divide. For example instead of 1.99 USD, store price as 199 US cents
* Use `Decimal` type
* `Decimal` type is much slower

```pycon



```


---
url: https://python3.info/basics/type-mapping/getitem.html
---

# Mapping Getitem
* Key lookup is very efficient `O(1)`
* `[...]` throws `KeyError` exception if key not found in `dict`
* `.get()` returns `None` if key not found
* `.get()` can have default value, if key not found

```pycon



```

## Getitem Method
* If key exist - return value
* If key is missing - raises `KeyError` exception

```pycon



```

## Get Method
* If key exist - return value
* If key is missing - `None` or default value (if specified)

```pycon



```

## Recap
* Key lookup is very efficient `O(1)`
* For key lookup you can use `dict[...]` or `dict.get()`, works the same way if key exist
* `dict[key]` throws `KeyError` exception if key not found in `dict`
* `dict.get()` returns `None` if key not found
* `dict.get()` can have default value, if key not found

```pycon



```


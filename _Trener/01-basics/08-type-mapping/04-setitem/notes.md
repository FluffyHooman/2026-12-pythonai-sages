---
url: https://python3.info/basics/type-mapping/setitem.html
---

# Mapping Setitem
* Adds if value not exist
* Updates if value exist

```pycon



```

## Setitem
* if key is missing: adds key-value pair
* if key exist: overwrites value
* setitem - `data[key] = value`

```pycon



```

## Update Method
* if key is missing: adds key-value pair
* if key exist: overwrites value
* Can update multiple values at once

```pycon



```

## Merge Operator
* Merge (`|`) adds two dictionaries
* Since Python 3.9: `PEP-584` -- Add Union Operators To dict

```pycon



```

## Increment Merge Operator
* Update (`|=`) adds right-hand dictionary to left-hand dictionary
* Since Python 3.9: `PEP-584` -- Add Union Operators To dict

```pycon



```

## Recap
* Adds if value not exist
* Updates if value exist
* Setitem: `dict[key] = value`
* Update method: `dict.update(key=value)` or `dict.update({'key': value})`
* Merge operator: `a | b`, `a |= b`

```pycon



```


---
url: https://python3.info/intermediate/enum/auto.html
---

# Enum Auto
* `auto()`
* Automatically generated value
* Care must be taken if mixing *auto()* with manually specified values.
* If used, the `Enum` machinery will call an `Enum._generate_next_value_()` to get an appropriate value.
* `Enum._generate_next_value_()` can be overridden to customize the values used by *auto*.

```pycon



```

## StrEnum
* Automatically generated string values
* By default: lower-cased version of the member's name

```pycon



```

## IntEnum
* Automatically generated integer values
* By default: last value plus one

```pycon



```

## Flag
* Automatically generated power-of-two values
* By default: first power-of-two greater than the last value

```pycon



```


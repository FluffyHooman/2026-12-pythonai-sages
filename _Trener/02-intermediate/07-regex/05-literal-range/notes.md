---
url: https://python3.info/intermediate/regex/literal-range.html
---

# Regex Literal Range
* `[a-z]` - Range
* `[a-z]` - any lowercase ASCII letter from `a` to `z`
* `[A-Z]` - any uppercase ASCII letter from `A` to `Z`
* `[0-9]` - any digit from `0` to `9`
* `[a-zA-Z]` - any ASCII letter from: `a` to `z` or from `A` to `Z`
* `[A-z]` - any ASCII letter from: `a` to `z` or from `A` to `Z`
* `[a-zA-Z0-9]` - any ASCII letter from `a` to `z` or from `A` to `Z` or digit from `0` to `9`

```pycon



```

## Lowercase Letters
* `string = 'Hello Alice'`
* `[a-z]` - any lowercase ASCII letter from `a` to `z`

```pycon



```

## Uppercase Letters
* `string = 'Hello Alice'`
* `[A-Z]` - any uppercase ASCII letter from `A` to `Z`

```pycon



```

## Digits
* `string = 'Hello Alice'`
* `[0-9]` - any digit from `0` to `9`

```pycon



```

## Mixed
* `string = 'Hello Alice'`
* `[a-zA-Z]` - any ASCII letter from: `a` to `z` or from `A` to `Z`
* `[a-zA-Z0-9]` - any ASCII letter from `a` to `z` or from `A` to `Z` or digit from `0` to `9`

```pycon



```

## Other Ranges
* Ranges not necessarily need to be from a-z, A-Z or 0-9.
* They can be defined for any characters that have a particular order in ASCII table.
* `string = 'Hello Alice'`
* `[e-x]` - any ASCII letter from `e` to `x`
* `[2-7]` - any digit from `2` to `7`
* `[e-xD-J2-7]` - any ASCII letter from `e` to `x` or from `D` to `J` or digit from `2` to `7`
* `[a-fA-F0-9]` - any ASCII letter from `a` to `f` or from `A` to `F` or digit from `0` to `9` (hexadecimal digits: abcdefABCDEF0123456789)

```pycon



```

## Invalid Range
* `string = 'Hello Alice'`
* `[z-a]` - invalid range
* `[a-Z]` - invalid range
* `[Z-a]` - valid range

```pycon



```


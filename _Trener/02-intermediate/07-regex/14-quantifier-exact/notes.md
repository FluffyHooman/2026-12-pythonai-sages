---
url: https://python3.info/intermediate/regex/quantifier-exact.html
---

# Regex Quantifier Exact
* Quantifier specifies how many occurrences of preceding qualifier or character class
* Exact

```pycon



```

## Problem
* `string = 'Hello 1234'`
* `r'\d\d\d\d'` - four digits

```pycon



```

## Solution
* `string = 'Hello 1234'`
* `r'\d{4}'` - four digits

```pycon



```

## One vs Many
* `string = 'Hello 1234'`
* `r'\d{4}'` - one four-digit match
* `r'\d{1}'` - four one-digit matches

```pycon



```

## Zero
* `string = 'Hello 1234'`
* `r'\d{0}'` - digit, zero times
* zero (none) digits is a valid match for `\d{0}`

```pycon



```

## Errors
* `string = 'Hello 1234'`
* `r'{4}'` - error
* Quantifiers require preceding object
* They never exist alone

```pycon



```


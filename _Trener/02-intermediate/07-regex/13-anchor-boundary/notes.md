---
url: https://python3.info/intermediate/regex/anchor-boundary.html
---

# Regex Anchor Boundary
* Matches the empty string, but only at the beginning or end of a word
* `\b` - word boundary
* `\B` - anything but word boundary

```pycon



```

## Problem
* Example: `string = 'Hello the: Alice'`
* `r' [a-z][a-z][a-z] '` - three lowercase letters surrounded by spaces
* `r' [a-z][a-z][a-z][ :,)\[\]{]'` - three lowercase letters surrounded by spaces or punctuation
* `r'[ ,:\(\[\{][a-z][a-z][a-z][ ,:;\)\]\}]'` - three lowercase letters surrounded by spaces or punctuation

```pycon



```

## Boundary
* `\b` - word boundary
* Example: `string = 'Hello the: Alice'`
* `r' [a-z][a-z][a-z]\b'` - three lowercase letters preceded by a space and followed by a word boundary
* `r'\b[a-z][a-z][a-z]\b'` - three lowercase letters preceded and followed by a word boundary

```pycon



```

## Non-Boundary
* `\B` - anything but word boundary
* Example: `string = 'Hello the: Alice'`
* `r'\B[a-z][a-z][a-z]\B'` - three lowercase letters preceded and followed by a non-word boundary

```pycon



```

## Both
* `\b` - word boundary
* `\B` - anything but word boundary
* Example: `string = 'Hello the: Alice'`
* `r'\B[a-z][a-z][a-z]\b'` - three lowercase letters preceded by a non-word boundary and followed by a word boundary
* `r'\b[a-z][a-z][a-z]\B'` - three lowercase letters preceded by a word boundary and followed by a non-word boundary

```pycon



```


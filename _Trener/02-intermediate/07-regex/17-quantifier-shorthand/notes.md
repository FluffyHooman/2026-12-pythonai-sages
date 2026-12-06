---
url: https://python3.info/intermediate/regex/quantifier-shorthand.html
---

# Regex Quantifier Shorthand

```pycon



```

## 1 to Infinity
* `+` - minimum 1 repetitions, no maximum, prefer longer (alias to `{1,}`)
* `+?` - minimum 1 repetitions, no maximum, prefer shorter (alias to `{1,}?`)

```pycon



```

## 0 to Infinity
* `*` - minimum 0 repetitions, no maximum, prefer longer (alias to `{0,}`)
* `*?` - minimum 0 repetitions, no maximum, prefer shorter (alias to `{0,}?`)

```pycon



```

## 0 or 1 (Optional)
* `?` - minimum 0 repetitions, maximum 1 repetitions, prefer longer (alias to `{0,1}`)
* `??` - minimum 0 repetitions, maximum 1 repetition, prefer shorter (alias to `{0,1}?`)

```pycon



```


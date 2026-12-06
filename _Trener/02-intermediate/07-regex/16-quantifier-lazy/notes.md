---
url: https://python3.info/intermediate/regex/quantifier-lazy.html
---

# Regex Quantifier Lazy
* Quantifier specifies how many occurrences of preceding qualifier or character class
* Prefer shortest matches
* Works better with strings
* Not that good results for numbers
* Non-greedy
* `{n,m}?` - minimum `n` repetitions, maximum `m` times, prefer shorter
* `{,n}?` - maximum `n` repetitions, prefer shorter
* `{n,}?` - minimum `n` repetitions, prefer shorter
* `{0,1}?` - minimum 0 repetitions, maximum 1 repetitions (maybe)

```pycon



```

## Bounded
* `string = 'Hello 1234'`
* `r'\d{2,3}'` - digit, minimum 2, maximum 3, prefer longer
* `r'\d{2,3}?'` - digit, minimum 2, maximum 3, prefer shorter

```pycon



```

## No Upper-Bound
* `string = 'Hello 1234'`
* `r'\d{2,}?'` - digit, minimum 2, no maximum, prefer shorter

```pycon



```

## No Lower-Bound
* `string = 'Hello 1234'`
* `r'\d{,3}?'` - digit, no minimum, maximum 3, prefer shorter

```pycon



```


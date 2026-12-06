---
url: https://python3.info/intermediate/regex/quantifier-greedy.html
---

# Regex Quantifier Greedy
* Quantifier specifies how many occurrences of preceding qualifier or character class
* Prefer longest matches
* Works better with numbers
* Not that good results for strings
* Default behavior
* `{n,m}` - minimum `n` repetitions, maximum `m` times, prefer longer
* `{,n}` - maximum `n` repetitions, prefer longer
* `{n,}` - minimum `n` repetitions, prefer longer

```pycon



```

## Bounded
* `string = 'Hello 1234'`
* `r'\d{1,4}'` - digit, minimum 1, maximum 4, prefer longer
* `r'\d{1,3}'` - digit, minimum 1, maximum 3, prefer longer
* `r'\d{2,3}'` - digit, minimum 2, maximum 3, prefer longer

```pycon



```

## Zero Lower-Bound
* `string = 'Hello 1234'`
* `r'\d{0,4}'` - digit, minimum 0, maximum 4, prefer longer
* zero (none) digits is a valid match for `\d{0,}`

```pycon



```

## No Upper-Bound
* `string = 'Hello 1234'`
* `r'\d{1,}'` - digit, minimum 1, no maximum, prefer longer
* `r'\d{4,}'` - digit, minimum 4, no maximum, prefer longer
* `r'\d{5,}'` - digit, minimum 5, no maximum, prefer longer

```pycon



```

## No Lower-Bound
* `string = 'Hello 1234'`
* `r'\d{,4}'` - digit, no minimum, maximum 4, prefer longer
* `r'\d{0,4}'` - digit, no minimum, maximum 4, prefer longer
* zero (none) digits is a valid match for `\d{,4}` and `\d{0,4}`

```pycon



```


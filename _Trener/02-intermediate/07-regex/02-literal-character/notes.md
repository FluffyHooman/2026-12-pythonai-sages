---
url: https://python3.info/intermediate/regex/literal-character.html
---

# Regex Literal Character
* Literals specifies what to find.

```pycon



```

## Lowercase Letters
* `string = 'Hello Alice'`
* `r'a'` - lowercase letter `a`
* `r'e'` - lowercase letter `e`
* `r'l'` - lowercase letter `l`

```pycon



```

## Uppercase Letters
* `string = 'Hello Alice'`
* `r'H'` - uppercase letter `H`
* `r'h'` - lowercase letter `h`

```pycon



```

## IGNORECASE Flag
* `string = 'Hello Alice'`
* Flag to ignore case sensitivity (do not differentiate between uppercase and lowercase letters)
* `re.IGNORECASE` (preferred)
* `re.I`

```pycon



```

## Digits
* `string = 'Hello 1234'`
* `1` - digit `1` (`int`)
* `r'1'` - digit `1` (`str`)

```pycon



```

## Special Characters
* `string = 'Hello Alice!'`
* `r'!'` - exclamation mark
* `r' '` - space character

```pycon



```

## Escape
* `string = 'Hello Alice?'`
* `r'?'` - question mark
* `r'\?'` - escaped question mark

```pycon



```


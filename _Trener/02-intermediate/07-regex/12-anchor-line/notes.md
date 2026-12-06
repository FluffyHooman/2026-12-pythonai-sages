---
url: https://python3.info/intermediate/regex/anchor-line.html
---

# Regex Anchor Line
* `^` - start of line
* `$` - end of line
* When flag `re.MULTILINE` is present, `^` and `$` will match start and end of each line in a multiline string.

```pycon



```

## Start
* `string = 'Hello Alice'`
* `^` - start of a line
* `^.` - any character at the start of a line

```pycon



```

## End
* `string = 'Hello Alice'`
* `$` - end of a line
* `.$` - any character at the end of a line

```pycon



```

## Negation vs Line Start
* `string = 'Hello Alice'`
* `[a-z]` - any lowercase ASCII letter
* `[^a-z]` - anything but lowercase ASCII letter
* `^[a-z]` - any lowercase ASCII letter at the start of a line
* `^[^a-z]` - anything but lowercase ASCII letter at the start of a line

```pycon



```

## Multiline String
* Multiline strings are in fact one line with multiple newline characters (`\n`)
* Python by default does not treat multiline strings differently unless flag `re.MULTILINE` is used.
* `string = 'Hello\nAlice'`
* `\A.` - any character at the start of a string
* `.\Z` - any character at the end of a string
* `^.` - any character at the start of a line
* `.$` - any character at the end of a line

```pycon



```

## MULTILINE Flag
* Anchors `^` and `$` changes meaning
* Anchors `\A` and `\Z` behave the same
* `re.MULTILINE`
* `re.M`
* `string = 'Hello\nAlice'`
* `\A.` - any character at the start of a string
* `.\Z` - any character at the end of a string
* `^.` - any character at the start of a line
* `.$` - any character at the end of a line

```pycon



```


---
url: https://python3.info/intermediate/regex/category-word.html
---

# Regex Category Word
* `\w` - any unicode alphabet character: lowercase, uppercase, numbers, underscores, national characters
* `\W` - anything but any unicode alphabet character (i.e. whitespace, dots, comas, dashes)
* lowercase letters
* uppercase letters
* digits
* underscores (`_`)
* national characters: ąćęłńóśżź... and ĄĆĘŁŃÓŚŻŹ... (uppercase and lowercase)

```pycon



```

## Problem
* `string = 'Cześć'`
* Word "cześć" means "hello" in Polish
* Using character class `[a-z]` we want to find all lowercase letters in the string
* However, only ASCII letters are matched, national characters are ignored
* `ASCII Table <https://python3.info/_images/encoding-ascii.png>`__

```pycon



```

## Word Character
* `\w` - matches any unicode alphabet character: lowercase, uppercase, numbers, underscores, national characters

```pycon



```

## Not-Word Character

```pycon



```

## Flags
* `ASCII Table <https://python3.info/_images/encoding-ascii.png>`__
* `re.UNICODE` - matches national characters (uppercase and lowercase) while using `\w` and `\W`
* `re.ASCII` - matches only ASCII characters, can potentially improve speed in string where national characters are not used
* `re.U` is an alias for `re.UNICODE`
* `re.A` is an alias for `re.ASCII`
* By default, `re.UNICODE` flag is turned on

```pycon



```


---
url: https://python3.info/intermediate/regex/about.html
---

# Regex About
* Also known as: `re`, `regex`, `regexp`, `Regular Expressions`

```pycon



```

## Python
* `import re`
* `re.findall()` - find all occurrences of pattern in string, returns `list[str]`
* `re.finditer()` - find first occurrence of pattern in string, returns `Iterator[re.Match]`
* `re.search()` - find first occurrence of pattern in string, returns `re.Match` (stops after first match)
* `re.match()` - check if string matches pattern, used in validation: phone, email, tax id, etc., returns `re.Match`
* `re.compile()` - compile pattern into object for further use, for example in the loop, returns `re.Pattern`
* `re.split()` - split string by pattern, returns `list[str]`
* `re.sub()` - substitute pattern in string with something else, returns `str`

```pycon



```

## Syntax
* Character Class - what to find (single character)
* Qualifiers - range to find (range)
* Negation
* Quantifiers - how many occurrences of preceding qualifier or character class
* Groups
* Look Ahead and Look Behind
* Flags
* Extensions
* `[]` - Qualifier
* `{}` - Quantifier
* `()` - Groups

```pycon



```

## Under the Hood
* `ASCII Table <https://python3.info/_images/encoding-ascii.png>`__
* `chr()` - returns a string representing a character whose Unicode code point is the integer passed, for example `chr(65)` returns `'A'`
* `ord()` - returns an integer representing the Unicode code point of the character, for example `ord('A')` returns `65`
* `re.DEBUG` - flag to show how regular expression is parsed and executed

```pycon



```

## Visualization
* https://regexper.com/
* https://regex101.com/

```pycon



```

## Further Reading
* https://www.youtube.com/watch?v=BmF-gEYXWVM&list=PLv4THqSPE6meFeo_jNLgUVKkP40UstIQv&index=3
* Kinsley, Harrison "Sentdex". Python 3 Programming Tutorial - Regular Expressions / Regex with re. Year: 2014. Retrieved: 2021-04-11. URL: https://www.youtube.com/watch?v=sZyAn2TW7GY
* https://www.rexegg.com/regex-trick-conditional-replacement.html
* https://www.rexegg.com/regex-lookarounds.html
* https://www.rexegg.com/regex-anchors.html#z

```pycon



```


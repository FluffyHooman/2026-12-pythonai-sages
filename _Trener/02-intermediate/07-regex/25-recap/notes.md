---
url: https://python3.info/intermediate/regex/recap.html
---

# Regex Recap

```pycon



```

## Literals
* Also known as "Literal Characters"
* Occurrence of that character in the string

```pycon



```

## Classes
* Also known as "Character Classes"
* One out of several characters

```pycon



```

## Metacharacters
* Special characters

```pycon



```

## Anchors
* Match a position before, after, or between characters

```pycon



```

## Negation
* Negation logically inverts qualifier

```pycon



```

## Shorthands
* Shorthand Character Classes

```pycon



```

## Quantifiers
* Repetition
* How many occurrences of preceding token
* Exact - exactly number of times
* Greedy - prefer longest match, works better with numbers, (default)
* Lazy - prefer shortest matches - works better with strings

```pycon



```

## Groups
* Catch expression results
* Can be named or positional

```pycon



```

## Backreference
* Match the same string as previously matched by a capturing group

```pycon



```

## Flags
* `re.ASCII` - perform ASCII-only matching instead of full Unicode matching
* `re.IGNORECASE` - case-insensitive search
* `re.LOCALE` - case-insensitive matching dependent on the current locale (deprecated)
* `re.MULTILINE` - match can start in one line, and end in another
* `re.DOTALL` - dot (`.`) matches also newline characters
* `re.UNICODE` - turns on unicode character support for `\w`
* `re.VERBOSE` - ignores spaces (except `\s`) and allows for comments in in `re.compile()`
* `re.DEBUG` - display debugging information during pattern compilation

```pycon



```

## Python
* `re.findall()` - all matches at once, returns `list[str]`
* `re.finditer()` - all matches one at a time, returns `Iterator[re.Match]`
* `re.search()` - whether string contains (stop after first match), returns `re.Match | None`
* `re.match()` - whether string matches pattern (validation, np. email, ssn, tax id, phone), returns `re.Match | None`
* `re.split()` - splits string by pattern, returns `list[str]`
* `re.sub()` - replaces group matches in string (works best with named groups), returns `str`
* `re.compile()` - prepares pattern for further use (match against it), returns `re.Pattern`

```pycon



```


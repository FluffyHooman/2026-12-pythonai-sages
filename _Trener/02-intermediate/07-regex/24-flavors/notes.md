---
url: https://python3.info/intermediate/regex/flavors.html
---

# Regex Flavors
* In other programming languages
* PCRE - Perl Compatible Regular Expressions

```pycon



```

## Literals
* In Python we use raw-string (`r'...'`)
* In JavaScript we use `/pattern/flags`

```pycon



```

## Compile

```pycon



```

## Flags
* In Python we use raw-string (`r'...'`)
* In JavaScript we use `/pattern/flags`

```pycon



```

## Named Groups
* In Python we use `(?P<name>...)`
* In JavaScript we use `(?<name>...)`

```pycon



```

## Range
* `[a-Z]` == `[a-zA-Z]`
* `[a-9]` == `[a-zA-Z0-9]`
* Works in other languages, but not in Python

```pycon



```

## Group Backreference
* `\g<name>` - Python
* `\g<1>` - Python
* `\1`
* `$1` - grep, egrep, Jetbrains IDE

```pycon



```

## Named Ranges
* `[:alpha:]` - Alphabetic character `[a-zA-Z]`
* `[:alnum:]` - Alphabetic and numeric character `[a-zA-Z0-9]`
* `[:blank:]` - Space or tab
* `[:cntrl:]` - Control character
* `[:digit:]` - Digit
* `[:graph:]` - Non-blank character (excludes spaces, control characters, and similar)
* `[:lower:]` - Lowercase alphabetical character
* `[:print:]` - Like [:graph:], but includes the space character
* `[:punct:]` - Punctuation character
* `[:space:]` - Whitespace character (`[:blank:]`, newline, carriage return, etc.)
* `[:upper:]` - Uppercase alphabetical
* `[:xdigit:]` - Digit allowed in a hexadecimal number (i.e., 0-9a-fA-F)
* `[:word:]` - A character in one of the following Unicode general categories Letter, Mark, Number, Connector_Punctuation
* `[:ascii:]` - A character in the ASCII character set

```pycon



```


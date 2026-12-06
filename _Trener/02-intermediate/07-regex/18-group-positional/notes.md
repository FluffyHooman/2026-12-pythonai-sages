---
url: https://python3.info/intermediate/regex/group-positional.html
---

# Regex Positional Group
* Catch expression results
* `(...)` - unnamed (positional) group
* Used when you want to extract specific information from a string

```pycon



```

## Problem
* `string = 'Hello Alice'`
* `r'Hello \w+'` - matches entire string, but does not capture Alice

```pycon



```

## One Group
* `string = 'Hello Alice'`
* `r'Hello (\w+)'` - capture Alice

```pycon



```

## Many Groups
* `string = 'Hello Alice Apricot'`
* `r'Hello (\w+) (\w+)'` - capture Alice and Apricot

```pycon



```

## Search
* With groups it is often more useful to use `re.search()` instead of `re.findall()`
* `re.search()` returns a match object that allows you to access the groups directly
* `string = 'Hello Alice Apricot'`
* `r'Hello (\w+) (\w+)'` - capture Alice and Apricot
* `result.group(1)` - Alice
* `result.group(2)` - Apricot
* `result.groups()` - ('Alice', 'Apricot')

```pycon



```


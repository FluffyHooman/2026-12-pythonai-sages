---
url: https://python3.info/intermediate/regex/group-named.html
---

# Regex Named Group
* Catch expression results
* `(?P<myname>...)` - named group `myname`

```pycon



```

## Problem
* `string = 'Hello Alice Apricot'`
* `Hello (\w+) (\w+)` - two unnamed groups with first and last name

```pycon



```

## Solution
* `string = 'Hello Alice Apricot'`
* `Hello (?P<firstname>\w+) (?P<lastname>\w+)` - two named groups with first and last name
* `(?P<myname>...)` - named group `myname`

```pycon



```


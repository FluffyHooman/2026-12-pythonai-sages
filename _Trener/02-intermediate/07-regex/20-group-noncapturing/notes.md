---
url: https://python3.info/intermediate/regex/group-noncapturing.html
---

# Regex Non-Capturing Group
* Catch expression results
* `(?:...)` - non-capturing group

```pycon



```

## Non-Capturing Group
* `(?:...)` - non-capturing group
* Discard the group from the results
* Used when you want to use parentheses to group a part of the regular expression
* Ordinal suffixes: `st`, `nd`, `rd`, `th`
* `string = 'January 2nd, 2000'`
* `r'(\w+) (\d+), (\d+)'` - capture month, day, year
* `r'(\w+) (\d+)nd, (\d+)'` - capture month, day, year with ordinal suffix `nd`
* `r'(\w+) (\d+)st|nd|rd|th, (\d+)'` - capture month, day, year with ordinal suffix `st`, `nd`, `rd`, `th` - not working
* `r'(\w+) (\d+)[st|nd|rd|th], (\d+)'` - capture month, day, year with ordinal suffix `st`, `nd`, `rd`, `th` - not working
* `r'(\w+) (\d+)[snrt][tdh], (\d+)'` - capture month, day, year with ordinal suffix `st`, `nd`, `rd`, `th` - working but invalid (captures `rh`)
* `r'(\w+) (\d+)(?:st|nd|rd|th), (\d+)'` - capture month, day, year with non-capturing ordinal suffix

```pycon



```


---
url: https://python3.info/intermediate/regex/category-space.html
---

# Regex Category Space
* `\s` - whitespace (space, tab, newline, non-breaking space, vertical space, form feed, etc.)
* `\S` - anything but whitespace

```pycon



```

## Space
* `string = 'Hello\nAlice Apricot'`
* `[ \n\t\r\v\f]` - matches space, newline, tab, carriage return, vertical space, form feed
* `\s` - matches all whitespace (space, tab, newline, non-breaking space, vertical space, form feed, etc.)

```pycon



```

## Not-Space
* `string = 'Hello\nAlice Apricot'`
* `[^ \n\t\r\v\f]` - matches anything but space, newline, tab, carriage return, vertical space, form feed
* `\S` - matches anything but whitespace (space, tab, newline, non-breaking space, vertical space, form feed, etc.)

```pycon



```


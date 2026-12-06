---
url: https://python3.info/intermediate/regex/group-reference.html
---

# Regex Group Reference
* `\g<number>` - backreferencing by position
* `\g<name>` - backreferencing by name
* `(?P=name)` - backreferencing by name
* Note, that for backreference, must use raw-sting or double backslash

```pycon



```

## Backreference
* Recall the value of a group in the regular expression
* `(?P<myname>\w+?)` - capture the pattern in a group named `myname`
* `(?P=myname)` - backreference to the group named `myname`
* `string = '<p>Hello Alice</p>'`
* `pattern = r'<(?P<tag>\w+)>(?:.+)</(?P=tag)>'`

```pycon



```

## Recall Group by Position
* `string = '<p>Hello Alice</p>'`
* `pattern = r'<p>(.+)</p>'`
* `replace = r'<strong>\g<1></strong>'`
* `\g<number>` - backreferencing by position

```pycon



```

## Recall Group by Name
* `string = '<p>Hello Alice</p>'`
* `pattern = r'<p>(?P<text>.+)</p>'`
* `replace = r'<strong>\g<text></strong>'`
* `\g<name>` - backreferencing by name

```pycon



```


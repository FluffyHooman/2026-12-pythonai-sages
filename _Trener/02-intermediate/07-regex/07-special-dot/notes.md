---
url: https://python3.info/intermediate/regex/special-dot.html
---

# Regex Special Dot
* `.` - any character except a newline
* `\.` - dot character
* With flag `re.DOTALL` will also match a newline character

```pycon



```

## Any Character
* `string = 'Hello Alice'`
* `.` - any character except a newline

```pycon



```

## Literally Dot
* `string = 'Hello. Alice.'`
* `\.` - literally dot character

```pycon



```

## DOTALL Flag
* By default `.` does not match a newline character (`\n`)
* `re.DOTALL` - changes meaning of `.` to any character including a newline
* `string = 'Hello\nAlice'`
* `string = 'Hello\r\nAlice'`

```pycon



```


---
url: https://python3.info/basics/files/write.html
---

# Files Write
* Creates file if not exists
* Truncate the file before writing
* Works with both relative and absolute path
* Fails when directory with file cannot be accessed
* `mode` parameter to `open()` function is required
* Line must end with a newline `\n` character
* File must end with a newline `\n` character

```pycon



```

## Line
* Line must end with a newline `\n` character
* File must end with a newline `\n` character
* POSIX Definition: A sequence of zero or more non-<newline> characters plus a terminating <newline> character.

```pycon



```

## Open for Writing
* Python will create file if it does not exist
* By default, file is opened in text mode
* Always remember to close file

```pycon



```

## Write One Line

```pycon



```

## Write Many Lines
* Write a list of lines to the file.
* Method `.writelines()` does not add a line separator (`\n`)!!
* Each line must add a separator at the end
* Remember to add a newline character at the end of the line

```pycon



```

## Write Non-Str Data
* Join works only for strings
* Conversion to `str` must be performed before adding a separator and writing to file
* Remember to add a newline character at the end of the line

```pycon



```

## Context Manager
* Context managers use `with ... as ...:` syntax
* Context manager closes the file automatically upon block exit (dedent)
* Remember to add a newline character at the end of the line

```pycon



```

## Recap
* Creates file if not exists
* Truncate the file before writing
* Works with both relative and absolute path
* Fails when directory with file cannot be accessed
* `mode` parameter to `open()` function is required
* Line must end with a newline `\n` character
* File must end with a newline `\n` character

```pycon



```


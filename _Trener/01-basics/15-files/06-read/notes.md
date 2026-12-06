---
url: https://python3.info/basics/files/read.html
---

# Files Read
* Works with both relative and absolute path
* Fails when directory with file cannot be accessed
* Fails when file cannot be accessed
* Uses context manager
* `mode` parameter to `open()` function is optional (defaults to `mode='rt'`)

```pycon



```

## Open for Reading

```pycon



```

## Read File at Once
* Always remember to close file
* Note, that whole file must fit into memory
* Line ends with newline character `\n`, so you may want to use `str.strip()`

```pycon



```

## Read One Line from File
* Always remember to close file
* Line ends with newline character `\n`, so you may want to use `str.strip()`

```pycon



```

## Read All Lines from File
* Always remember to close file
* Note, that whole file must fit into memory
* Each line ends with newline character `\n`, so you may want to use `str.strip()` in comprehension

```pycon



```

## Reading File as Generator
* Always remember to close file
* Use generator (`file`) to iterate over other lines
* Each line ends with newline character `\n`, so you may want to use `str.strip()`
* Also remember, that `print()` adds its own newline character, because `print(..., end='\n')` by default
* You may end up with double newlines if you don't use `str.strip()` or change `print(..., end)` behavior

```pycon



```

## Read Using Context Manager
* Context managers use `with ... as ...:` syntax
* It closes file automatically upon block exit (dedent)
* Using context manager is best practice

```pycon



```

## Seek
* Move file pointer to specific position
* Then next read will start from that position

```pycon



```

## Reading From One File and Writing to Another

```pycon



```


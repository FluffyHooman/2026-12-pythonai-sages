---
url: https://python3.info/intermediate/pathlib/path.html
---

# Pathlib Path
* `Path.absolute()` - Get the absolute path
* `Path.resolve()` - Get the absolute path
* `Path.relative_to(other)` - Get the relative path to another path
* `Path.match(pattern)` - Check if the path matches a pattern
* `Path.is_absolute()` - Check if the path is absolute
* `Path.is_relative_to(other)` - Check if the path is relative to another path
* Joining paths with the `/` operator
* `Path.glob()` - Find files matching a pattern
* `Path.rglob()` - Recursively find files matching a pattern

```pycon



```

## Absolute Path
* `Path.absolute()` - Get the absolute path (does not resolve symlinks)
* `Path.resolve()` - Get the absolute path (resolves symlinks)
* On macOS, `/tmp` is a symlink to `/private/tmp`

```pycon



```

## Is Absolute
* `Path.is_absolute()` - Check if the path is absolute

```pycon



```

## Relative Path
* `Path.relative_to(other)` - Get the relative path to another path

```pycon



```

## Is Relative To
* `Path.is_relative_to(other)` - Check if the path is relative to another path

```pycon



```

## Glob
* `Path.glob()` - Find files matching a pattern
* Example: `*.txt` matches all files with the `.txt` extension

```pycon



```

## RGlob
* `Path.rglob()` - Recursively find files matching a pattern
* Example: `*.txt` matches all files with the `.txt` extension (also in subdirectories)

```pycon



```

## Join Paths
* Joining paths with the `/` operator

```pycon



```


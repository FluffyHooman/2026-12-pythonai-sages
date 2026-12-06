---
url: https://python3.info/intermediate/pathlib/about.html
---

# Pathlib About
* Relative paths are relative to the current working directory
* Absolute paths start with root directory
* Python works with both relative and absolute path

```pycon



```

## Relative Paths
* Path is relative to currently running script
* Relative paths works the same on Windows and `*nix` (Linux, macOS, BSD, etc.)
* `.` - Current directory
* `..` - Parent directory

```pycon



```

## Absolute Paths
* Absolute path include all entries in the directories hierarchy
* Absolute path on `*nix` starts with root `/` dir
* Absolute path on Windows starts with drive letter

```pycon



```

## Windows Path Problem
* Problem with paths on Windows
* Use backslash (`\\`) as a path separator
* Use r-string for paths

```pycon



```

## Convention
* Never hardcode paths, use constant as a file name or file path
* Convention (singular form): `FILE`, `FILENAME`, `FILEPATH`, `PATH`
* Convention (plural form): `FILES`, `FILENAMES`, `FILEPATHS`, `PATHS`
* Note, that `PATH` is usually used for other purposes (`sys.path` or `os.getenv('PATH')`)

```pycon



```

## Recap
* Relative paths are relative to the current working directory
* Absolute paths start with root directory
* Python works with both relative and absolute path
* Path separator `/` (slash) is used on `*nix` operating systems: Linux, macOS, BSD and other POSIX compliant OSes (excluding older versions of Windows)
* Path separator `\` (backslash) is used on Windows
* In newer Windows versions both `\` and `/` works the same
* `.` - Current directory
* `..` - Parent directory
* Absolute path on `*nix` starts with root `/` dir
* Absolute path on Windows starts with drive letter
* Never hardcode paths, use constant as a file name or file path
* On Windows use r-string for paths

```pycon



```


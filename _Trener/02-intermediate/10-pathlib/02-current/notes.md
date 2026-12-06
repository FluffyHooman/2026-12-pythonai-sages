---
url: https://python3.info/intermediate/pathlib/current.html
---

# Pathlib Current

```pycon



```

## Current Working Directory
* `Path.cwd()` - get current working directory

```pycon



```

## Running File
* `__file__` - path of the running script

```pycon



```

## Base Directory
* `basedir = Path(__file__).parent` - directory of the running script
* `basedir = Path(__file__).resolve().parent` - directory of the running script, resolving symlinks

```pycon



```

## CWD vs Basedir
* `Path.cwd()` - current working directory
* `Path(__file__).parent` - directory of the running script
* `cwd`: /home/alice
* `__file__`: /tmp/main.py
* `basedir`: /tmp

```pycon



```


---
url: https://python3.info/intermediate/modules/venv.html
---

# Module venv
* Isolated Python environment
* Allows to have multiple versions of Python for one project
* For testing on different versions: `python3.14`, `python3.15`, `python3.16`
* Test libraries and frameworks before upgrading (create venv, install requirements, run tests, delete if fails)
* Allows to have different versions of libraries and frameworks for each project
* Difference between `venv` and `virtualenv`
* `venv` is bundled with Python since 3.3 (no installation required)
* `virtualenv` is independent package installed via `pip`
* `virtualenvwrapper` is additionally installed command line tools

```pycon



```

## Venv vs. Virtualenv

```pycon



```

## Create
* `.venv` is the name of venv folder
* See "Directory Naming Convention" below

```pycon



```

## Run Ad-Hoc
* Will run python with from virtual environment
* With all the modules already installed

```pycon



```

## Activate
* `bin` for macOS, Linux, BSD
* `Scripts` for Windows
* Note the direction of slash and backslash (OS dependent)

```pycon



```

## Install Modules Ad-Hoc

```pycon



```

## Directory Naming Convention
* No standard naming convention
* Naming directory like module (`venv`) name is a good idea
* Adding Python version is also a good practice
* Optionally naming per main framework/library version
* Dot at the beginning hides directory on Linux and macOS (but doesn't work on Windows)
* Underscore is Python convention for private/protected, but does not work for OS and Git

```pycon



```

## Good Practices
* `python3.15 -m venv -h`
* `python3.15 -m venv --upgrade-deps .venv`
* Place in your project directory
* Add venv directory to `.gitignore` (important!)
* Change prompt by appending at the end of `.venv/bin/activate`:

```pycon



```

## Bash Prompt
* Default on most Linux distributions
* `\e[`  - This string tells bash prompt to apply color from next character.
* `0;32m`  - This string represents the colors. The number before the; represent typeface. And the number after the ; represent color code.
* `\e[0m` - This string will tell the bash prompt to apply the color to the previous character.

```pycon



```

## Zsh Prompt
* Default on macOS
* Colors: black, blue, cyan, green, magenta, red, white, yellow

```pycon



```

## Shebang

```pycon



```

## Further Reading
* https://github.com/pypa/virtualenv/issues/2007

```pycon



```


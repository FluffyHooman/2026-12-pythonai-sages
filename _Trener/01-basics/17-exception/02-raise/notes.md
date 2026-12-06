---
url: https://python3.info/basics/exception/raise.html
---

# Exception Raise
* Used when error occurs
* You can catch exception and handles erroneous situation
* If file does not exists
* If no permissions to read file
* If function argument is invalid type (ie. `int('one')`)
* If value is incorrect (ie. negative Kelvin temperature)
* If network or database connection could not be established

```pycon



```

## Raising Exceptions
* Exceptions can have message
* You choose which exception best represent error

```pycon



```

## Hierarchy
* All exceptions derives from `BaseException`
* There are three most important exceptions: `KeyboardInterrupt`, `SystemExit`, `GeneratorExit`
* All others exceptions derive from `Exception`
* There are also warnings, which derives from `Warning`

```pycon



```


---
url: https://python3.info/basics/exception/except.html
---

# Exception Except
* `try` - block of code that may raise exception
* `try` is required and then one of the others blocks
* `except` - block of code that handles exception

```pycon



```

## Problem
* If Python encounter an exception, the whole program crashes

```pycon



```

## Solution
* Avoid using `except Exception`
* Always use specific exception like `ValueError`, `TypeError`, etc.

```pycon



```

## Catch Specific Exception
* Catch single exception

```pycon



```

## Catch Exception with Message
* Catch single exception

```pycon



```

## Catch Different Exceptions
* Catch exceptions with different handling

```pycon



```

## Catch Multiple Exception
* Catch exceptions with the same handling
* You can also capture the exception message with `(..., ...) as err`

```pycon



```

## Pokemon Exception Handling
* "Gotta catch 'em all"
* `Ctrl-C` raises `KeyboardInterrupt`
* Operating system shutdown raises `SystemExit`

```pycon



```


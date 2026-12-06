---
url: https://python3.info/advanced/exception/custom.html
---

# Exception Custom

```pycon



```

## Recap
* Keyword `raise` is used to raise an exception
* More information about exceptions can be found in the official documentation: https://docs.python.org/3/library/exceptions.html

```pycon



```

## Definition
* Class which inherits from `Exception`
* Exceptions should have `Error` at the end of their names (good practice)
* Exceptions can inherit from other exceptions too (e.g. `PermissionError`)

```pycon



```

## Raise
* Keyword `raise` is used to raise an exception
* While raising exception you can pass optional message
* Passing message is a good practice and it helps to debug
* Make sure your message is descriptive and precise, not generic

```pycon



```

## Catch

```pycon



```

## Embed Exception in a Class
* Exception can be embedded in a class
* Class serves as a namespace
* Example: `class Account` defines `Unauthorized(Exception)`
* Example: `class User` inherits from `Account` and `raise self.Unauthorized`

```pycon



```


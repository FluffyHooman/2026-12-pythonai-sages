---
url: https://python3.info/basics/syntax/comments.html
---

# Syntax Comments
* Block comments
* Multiline block comments
* Inline comments
* Docstring

```pycon



```

## Block Comments
* Convention: beginning of a line, `#`, space and then text
* `PEP-8` -- Style Guide for Python Code

```pycon



```

## Multiline Block Comments
* There are no multiline comments in Python
* You can create "multiline" comment, by commenting-out several consecutive lines
* Convention: beginning of a line, `#`, space and then text
* `PEP-8` -- Style Guide for Python Code

```pycon



```

## Inline Comments
* Convention: some code, two spaces, `#`, space and then text
* `PEP-8` -- Style Guide for Python Code

```pycon



```

## Docstring
* `PEP-257` -- Docstring Conventions
* Docstring is a first multiline comment in: file/module, class, method/function
* Used for `doctest`
* For multiline `str` always use three double quote (`"""`) characters

```pycon



```

## Recap
* Comments: block comments, multiline comments, inline comments, docstring
* After `#` rest of the line will be ignored
* Convention for block comment: beginning of a line, `#`, space and then text
* Convention for inline comment: some code, two spaces, `#`, space and then text
* Instead of comments write more readable code, which will be self-explanatory
* Never commit commented out code, use Version Control System instead - e.g.: `git blame`
* IDE has Local history (modifications) and you can compare file

```pycon



```


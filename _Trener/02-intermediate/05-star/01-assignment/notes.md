---
url: https://python3.info/intermediate/star/assignment.html
---

# Star Assignment
* Arbitrary Number of Arguments
* `a, b, *c = 1, 2, 3, 4, 5`
* Used when there is arbitrary number of values to unpack
* Could be used from start, middle, end
* There can't be multiple star expressions in one assignment statement
* `_` is regular variable name, not a special Python syntax
* `_` by convention is used for data we don't want to access in future

```pycon



```

## Recap
* `a, b, *c = 1, 2, 3, 4, 5`
* Used when there is arbitrary number of values to unpack
* Could be used from start, middle, end
* There can't be multiple star expressions in one assignment statement
* `_` is regular variable name, not a special Python syntax
* `_` by convention is used for data we don't want to access in future

```pycon



```

## Unpack Right
* Unpack values at the right side
* `firstname, lastname, *emails = ('Alice', 'Apricot', 'alice@example.com', 'alice@example.edu')`

```pycon



```

## Unpack Left
* Unpack values at the left side
* `*name, email_work, email_school = ('Alice', 'Apricot', 'alice@example.com', 'alice@example.edu')`

```pycon



```

## Unpack Middle
* Unpack values from the middle

```pycon



```

## Errors
* Cannot unpack from both sides at once

```pycon



```

## Skipping Values
* `_` is used to skip values
* It is a regular variable name, not a special Python syntax
* By convention it is used for data we don't want to access in future
* It can be used multiple times in the same statement

```pycon



```

## Multi Dimensional
* Unpack values from multi-dimensional data

```pycon



```

## For Loop Unpacking
* Use star expression to unpack values in for loop

```pycon



```


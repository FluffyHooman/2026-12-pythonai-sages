---
url: https://python3.info/basics/unpack/assignment.html
---

# Unpack Assignment
* Two types of assignments: Scalar, Unpacking
* `a = 1` - Assignment
* `a, b = 1, 2` - Unpacking assignment
* Number of objects at both sides must be the same
* Both left and right expression side brackets are optional

```pycon



```

## Assignment
* Scalar Assignment
* `identifier = object`
* `name = 'Alice'`
* `name = 'Alice', 'Apricot'`

```pycon



```

## Unpacking Assignment
* `iterable[identifier] = iterable[object]`
* `firstname, lastname = 'Alice', 'Apricot'`
* `firstname, lastname, age = 'Alice', 'Apricot', 30`

```pycon



```

## Number of Elements
* Number of both identifiers and values must be equal

```pycon



```

## Brackets
* Brackets does not define tuple, commas do
* Identifier brackets are optional
* Identifiers could be any Sequence (`tuple` or `list`)
* Values could be any Iterable (`tuple`, `list`, `set`)
* `firstname, lastname = 'Alice', 'Apricot'`
* `firstname, lastname = ('Alice', 'Apricot')`
* `firstname, lastname = ['Alice', 'Apricot']`
* `(firstname, lastname) = 'Alice', 'Apricot'`
* `(firstname, lastname) = ('Alice', 'Apricot')`
* `(firstname, lastname) = ['Alice', 'Apricot']`
* `[firstname, lastname] = 'Alice', 'Apricot'`
* `[firstname, lastname] = ('Alice', 'Apricot')`
* `[firstname, lastname] = ['Alice', 'Apricot']`

```pycon



```

## Nested
* `firstname, lastname, (email_work, email_school) = 'Alice', 'Apricot', ('alice@example.com', 'alice@example.edu')`

```pycon



```

## Swap
* Swap two variables
* `a = 'Alice'`
* `b = 'Bob'`
* `a, b = b, a`

```pycon



```

## Recap
* Two types of assignments: Scalar, Unpacking
* `a = 1` - Assignment
* `a, b = 1, 2` - Unpacking assignment
* Number of objects at both sides must be the same
* Both left and right expression side brackets are optional

```pycon



```


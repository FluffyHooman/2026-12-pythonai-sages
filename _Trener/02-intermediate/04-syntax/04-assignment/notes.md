---
url: https://python3.info/intermediate/syntax/assignment.html
---

# Syntax Assignment
* Four types of assignments: Scalar, Unpacking, Chained, Chained Unpacking Assignment
* `a = 1` - Assignment
* `a, b = 1, 2` - Unpacking assignment
* `a = b = 1` - Chained assignment
* `a, b = c, d = 1, 2` - Chained unpacking assignment
* Number of objects at both sides must be the same
* Both left and right expression side brackets are optional

```pycon



```

## Chained Assignment
* `identifier1 = identifier2 = object`
* `name1 = name2 = 'Alice'`
* `name1 = name2 = name3 = name4 = 'Alice'`

```pycon



```

## Chained Unpacking Assignment
* `iterable[identifier] = iterable[identifier] = iterable[object]`
* `firstname1, lastname1 = firstname2, lastname2 = 'Alice', 'Apricot'`

```pycon



```

## Brackets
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

## Recap
* Four types of assignments: Scalar, Unpacking, Chained, Chained Unpacking Assignment
* `a = 1` - Assignment
* `a, b = 1, 2` - Unpacking assignment
* `a = b = 1` - Chained assignment
* `a, b = c, d = 1, 2` - Chained unpacking assignment
* Number of objects at both sides must be the same
* Both left and right expression side brackets are optional

```pycon



```


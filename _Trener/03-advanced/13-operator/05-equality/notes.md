---
url: https://python3.info/advanced/operator/equality.html
---

# Operator Equality
* `a == b` - will call method "eq" on object `a` (`a.__eq__(b)`)
* `a != b` - will call method "ne" on object `a` (`a.__ne__(b)`)

```pycon



```

## Syntax

```pycon



```

## Problem

```pycon



```

## Solution
* When you compare objects with the same fields from two different classes
* Always remember to compare classes
* This way you avoid bug, when both has the same fields and values
* Eq Works at Both Sides

```pycon



```

## Operator
* `operator.eq(a, b)` - equal - `a.__eq__(b)`
* `operator.ne(a, b)` - not equal - `a.__ne__(b)`

```pycon



```


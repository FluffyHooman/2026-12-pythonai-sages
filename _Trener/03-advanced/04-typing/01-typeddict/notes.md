---
url: https://python3.info/advanced/typing/typeddict.html
---

# Typing TypedDict
* Since Python 3.8
* `PEP-589` -- TypedDict: Type Hints for Dictionaries with a Fixed Set of Keys
* `PEP-655` –- Marking individual TypedDict items as required or potentially-missing

```pycon



```

## Problem

```pycon



```

## Solution
* `myuser: User = {'firstname': 'Alice', 'lastname': 'Apricot'}` - ok
* `myuser: User = {'first_name': 'Alice', 'last_name': 'Apricot'}` - error
* `myuser: User = User(firstname='Alice', lastname='Apricot')` - ok

```pycon



```

## Optional Values
* `age: int | None`

```pycon



```

## Optional Keys
* Since Python 3.11
* `PEP-655` –- Marking individual TypedDict items as required or potentially-missing
* `Required`
* `NotRequired`

```pycon



```

## Total
* Since Python 3.11
* `total=True` (default) - all keys are required
* `total=False` - all keys are optional
* `PEP-655` –- Marking individual TypedDict items as required or potentially-missing

```pycon



```

## Field Access
* You can access fields by setitem, but not by attribute.
* `a['firstname']` - ok
* `a.firstname` - error (AttributeError: 'dict' object has no attribute 'firstname')

```pycon



```

## Is Instance
* `TypedDict` is a subclass of `dict`.

```pycon



```


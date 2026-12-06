---
url: https://python3.info/advanced/descriptor/about.html
---

# Descriptor About
* Add managed attributes to objects
* Outsource functionality into specialized classes
* Descriptors: `classmethod`, `staticmethod`, `property`, functions in general
* `__del__(self)` is reserved when object is being deleted by garbage collector (destructor)
* `__set_name()` After class creation, Python default metaclass will call it with cls and classname

```pycon



```

## Protocol
* `__set_name__(self, owner, name) -> None`
* `__get__(self, instance, owner) -> Any`
* `__set__(self, instance, value) -> None`
* `__delete__(self, instance) -> None`

```pycon



```

## Problem
* If one field need to have certain behavior -> Property
* If all fields need to have certain behavior -> Reflection
* If selected fields need to have certain behavior -> Descriptor

```pycon



```

## Solution

```pycon



```

## Inheritance

```pycon



```

## Builtin Descriptors
* Function are Descriptors
* Methods are Descriptors

```pycon



```


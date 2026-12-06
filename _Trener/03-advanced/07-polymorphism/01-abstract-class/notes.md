---
url: https://python3.info/advanced/polymorphism/abstract-class.html
---

# Polymorphism Abstract Class
* Since Python 3.0: `PEP-3119` -- Introducing Abstract Base Classes
* Cannot instantiate
* Possible to indicate which method must be implemented by child
* Inheriting class must implement all methods
* Some methods can have implementation
* Python Abstract Base Classes [#pydocabc]_

```pycon



```

## Syntax
* Inherit from `ABC`
* At least one method must be `abstractmethod`
* Body of the method is not important, it could be `raise NotImplementedError` or `pass`

```pycon



```

## Implement Abstract Methods
* All abstract methods must be covered
* Abstract base class can have regular (not abstract) methods
* Regular methods will be inherited as normal
* Regular methods does not need to be overwritten

```pycon



```

## ABCMeta
* Uses `metaclass=ABCMeta`
* Not recommended since Python 3.4
* Use inheriting `ABC` instead

```pycon



```

## Abstract Property
* `abc.abstractproperty` is deprecated since Python 3.3 and will be removed in Python 3.16
* Use `property` with `abc.abstractmethod` instead
* Oder is very important `@abstractmethod` can work only on methods not properties

```pycon



```

## Problem: Base Class Has No Abstract Method

```pycon



```

## Problem: Base Class Does Not Inherit From ABC

```pycon



```

## Problem: All Abstract Methods are not Implemented

```pycon



```

## Problem: Some Abstract Methods are not Implemented

```pycon



```

## Problem: Child Class has no Abstract Properties
* Using `property` and `abstractmethod`

```pycon



```

## Problem: Invalid Order of Decorators
* Invalid order of decorators: `@property` and `@abstractmethod`
* Should be: first `@property` then `@abstractmethod`

```pycon



```

## Problem: Overwrite ABC File

```pycon



```

## Further Reading
* https://docs.python.org/dev/library/collections.abc.html#collections-abstract-base-classes
* https://www.youtube.com/watch?v=S_ipdVNSFlo

```pycon



```


---
url: https://python3.info/advanced/encapsulation/about.html
---

# Encapsulation About

```pycon



```

## Direct Attribute Access
* Setting attibutes directly from outside of the class is not a good idea.
* It can lead to unexpected behavior and bugs.
* Example: `User.do_something()` acts differently based on the value of `User.authenticated` attribute
* Example: `User.authenticated` attribute can be set to `True` or `False` from outside of the class

```pycon



```

## Accessor Methods
* Accessors are methods that allow you to access and modify the attributes of a class.
* They are also known as getters and setters.
* They provide a way to control access to the attributes of a class.
* But, this is not a good idea either.

```pycon



```

## Encapsulation
* Encapsulation is the practice of hiding the internal state of an object and requiring all interaction to be performed through an object's methods.
* It allows for changing the internal implementation of an object without affecting the rest of the code.
* It is a fundamental principle of object-oriented programming.

```pycon



```


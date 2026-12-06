---
url: https://python3.info/advanced/metaprogramming/class-factory.html
---

# Metaprogramming Class Factory
* Metaclasses allow you to do 'extra things' when creating a class
* Allow customization of class instantiation
* Most commonly used as a class-factory
* Registering the new class with some registry
* Replace the class with something else entirely
* Inject logger instance
* Injecting static fields
* Ensure subclass implementation
* Metaclasses run when Python defines class (even if no instance is created)

```pycon



```

## Recap
* Functions are instances of a `function` class

```pycon



```

## Class Creation
* `type(str, tuple, dict)` will create a class object

```pycon



```

## Function Based Metaclass
* Metaclass is a function which returns a class

```pycon



```

## Usage

```pycon



```


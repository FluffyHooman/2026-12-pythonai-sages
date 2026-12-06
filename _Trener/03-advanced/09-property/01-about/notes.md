---
url: https://python3.info/advanced/property/about.html
---

# Property About
* Disable attribute modification
* Logging value access
* Check boundary
* Raise exceptions such as `ValueError` or `TypeError`
* Check argument type

```pycon



```

## Problem

```pycon



```

## Solution

```pycon



```

## Protocol
* `myattribute = property()` - creates property
* `@myattribute.getter` - getter for attribute
* `@myattribute.setter` - setter for attribute
* `@myattribute.deleter` - deleter for attribute
* Method name must be the same as attribute name
* `myattribute` has to be `property`
* `@property` - creates property and a getter

```pycon



```

## Property Descriptor
* `name = property()` - creates property
* Preferred way

```pycon



```

## Property Decorator
* `@property` - creates property and a getter
* Typically used when, there is only getter and no setter and deleter methods

```pycon



```

## Property callable
* `name = property(fget=get_name, fset=set_name, fdel=del_name, doc='docstring for "name" property')`
* Property's arguments are method references `get_name`, `set_name`, `del_name` and a docstring
* Not recommended

```pycon



```


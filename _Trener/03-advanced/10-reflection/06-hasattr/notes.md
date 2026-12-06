---
url: https://python3.info/advanced/reflection/hasattr.html
---

# Reflection Hasattr
* Check if object has attribute
* There is no `__hasattr__()` method
* Calling `hasattr(obj, attrname)`
* Will call `__getattribute__()` and checks if raises `AttributeError`
* If no exception, then return `True`
* If exception, then call `__getattr__()` and check
* If `__getattr__()` succeeds then return `True`
* If `__getattr__()` fail then return `False`

```pycon



```


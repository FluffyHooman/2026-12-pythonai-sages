---
url: https://python3.info/advanced/reflection/getattribute.html
---

# Reflection Getattribute
* Get Attribute if Exists
* Called for every time, when you want to access any attribute
* Before even checking if this attribute exists
* If attribute is not found, then raises `AttributeError` and calls `__getattr__()`
* Typing `obj.attrname`
* Will call `getattr(obj, attrname)`
* Which triggers `obj.__getattribute__(attrname)`
* If ok: then return value
* If error: then call `obj.__getattr__(attrname)`

```pycon



```


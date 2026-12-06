---
url: https://python3.info/basics/oop/inheritance.html
---

# OOP Inheritance
* Used to avoid code duplication
* Subclass inherits all fields and methods from baseclass

```pycon



```

## Problem

```pycon



```

## Solution

```pycon



```

## No Inheritance
* `Account` inherits from `object`
* `User` inherits from `object`
* `Admin` inherits from `object`

```pycon



```

## Single Inheritance
* `Account` inherits from `object`
* `User` inherits from `Account`
* `Admin` inherits from `Account`

```pycon



```

## Linear Inheritance
* `Account` inherits from `object`
* `User` inherits from `Account`
* `Admin` inherits from `User`
* `alice` is and instance of `Admin`
* `alice` is also an instance of `User` (because `Admin` inherits from `User`)
* `alice` is also an instance of `Account` (because `Admin` inherits from `User` which inherits from `Account`)

```pycon



```

## MRO
* `Account.mro()`
* `User.mro()`
* `Admin.mro()`

```pycon



```

## Everything Inherits from Object
* Everything in Python is an object
* All built-in types inherit from object
* All custom types inherit from object
* Even classes inherit from object
* `object` is where the original `__init__`, `__str__`, `__repr__` methods are defined

```pycon



```

## Bool/Int Inheritance
* `bool` inherits from `int`
* `int` inherits from `object`

```pycon



```


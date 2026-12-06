---
url: https://python3.info/advanced/inheritance/about.html
---

# Inheritance About
* no inheritance
* single inheritance
* linear inheritance
* multiple inheritance (mixin classes)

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

## Multiple Inheritance
* `Account` inherits from `User` and `Admin`

```pycon



```


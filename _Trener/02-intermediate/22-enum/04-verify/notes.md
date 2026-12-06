---
url: https://python3.info/intermediate/enum/verify.html
---

# Enum Verify
* `@unique`
* `enum.verify(UNIQUE)`
* `enum.verify(CONTINUOUS)`
* `enum.verify(NAMED_FLAGS)`

```pycon



```

## @unique
* Ensure that there are no duplicate values
* `from enum import unique`
* `@unique`

```pycon



```

## @verify(UNIQUE)
* Ensure that each value has only one name
* `from enum import verify, UNIQUE`
* `@verify(UNIQUE)`

```pycon



```

## @verify(CONTINUOUS)
* Ensure that there are no missing values between lowest and highest
* Designed to work with integer-valued members

```pycon



```

## @verify(NAMED_FLAGS)
* Ensure that any flag groups/masks contain only named flags
* Designed to work with integer-valued members

```pycon



```


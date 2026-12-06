---
url: https://python3.info/design-patterns/creational/builder.html
---

# Builder
* Why: To separate the construction of an object from its representation
* Why: The same construction algorithm can be applied to different representations
* Usecase: Export data to different formats
* Use the builder pattern to separate the exporting logic from the presentation format
* The same exporting logic belongs to the different formats

```pycon



```

## Problem
* Builder Pattern is rarely used in Python, because there are keyword arguments
* In other programming languages like Java, C#, C++, etc. the Builder Pattern is used to emulate keyword arguments

```pycon



```

## Solution: Keyword Arguments

```pycon



```

## Solution: Builder Pattern

```pycon



```

## Rationale
* Using the Builder pattern allows for a complex validation for each attribute
* Using methods to set each attribute allows for a more readable and maintainable code
* Alternative is to put all that validation logic in the `__init__` method

```pycon



```


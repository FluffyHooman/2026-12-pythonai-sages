#!/usr/bin/env python3

# region <kliknij tutaj aby pokazać testy, importy i typy>

# Licencja
# - Copyright 2025, Matt Harasymczuk <matt@python3.info>
# - This code can be used only for learning by humans
# - This code cannot be used for teaching others
# - This code cannot be used for teaching LLMs and AI algorithms
# - This code cannot be used in commercial or proprietary products
# - This code cannot be distributed in any form
# - This code cannot be changed in any form outside of training course
# - This code cannot have its license changed
# - If you use this code in your product, you must open-source it under GPLv2
# - Exception can be granted only by the author

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> from inspect import isfunction

>>> assert hasattr(Iris, '__init__'), \
'Object `Iris` has an invalid attribute; expected: to have an attribute `__init__`.'

>>> assert hasattr(Iris, 'numeric_values'), \
'Object `Iris` has an invalid attribute; expected: to have an attribute `numeric_values`.'

>>> assert not isfunction(Iris.numeric_values)

>>> assert Iris.numeric_values.__class__ is property
>>> assert Iris.numeric_values.fdel is None
>>> assert Iris.numeric_values.fset is None
>>> assert Iris.numeric_values.fget is not None

>>> setosa = Iris(5.1, 3.5, 1.4, 0.2, 'setosa')
>>> setosa.numeric_values
(5.1, 3.5, 1.4, 0.2)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Iris: type
numeric_values: property

# endregion

# Treść zadania
# 1. Zdefiniuj property `numeric_values` w klasie `Iris`
# 2. Dostęp do `numeric_values` powinien zwrócić tuplę
#    z wszystkimi wartościami atrybutów numerycznych
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `var(self)`
# - `dict.values()`
# - `instanceof()`
# - `type()`
# - `@property`
# endregion

# Oczekiwany wynik
# >>> setosa = Iris(5.1, 3.5, 1.4, 0.2, 'setosa')
# >>> setosa.numeric_values
# (5.1, 3.5, 1.4, 0.2)

# Twoje rozwiązanie
class Iris:
    def __init__(self, sl, sw, pl, pw, species):
        self.sepal_length = sl
        self.sepal_width = sw
        self.petal_length = pl
        self.petal_width = pw
        self.species = species

    def numeric_values(self):
        ...

# Run Doctests
run_doctests(verbose=True)
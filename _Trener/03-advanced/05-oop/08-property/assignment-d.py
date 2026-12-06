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

>>> assert hasattr(Iris, 'mean'), \
'Object `Iris` has an invalid attribute; expected: to have an attribute `mean`.'

>>> assert hasattr(Iris, 'sum'), \
'Object `Iris` has an invalid attribute; expected: to have an attribute `sum`.'

>>> assert hasattr(Iris, 'len'), \
'Object `Iris` has an invalid attribute; expected: to have an attribute `len`.'

>>> from inspect import isfunction
>>> assert isfunction(Iris.mean)
>>> assert isfunction(Iris.sum)
>>> assert isfunction(Iris.len)

>>> result = Iris(5.1, 3.5, 1.4, 0.2, 'setosa')
>>> result.len()
4
>>> result.sum()
10.2
>>> result.mean()
2.55
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Iris: type
sum: Callable[[object], float]
len: Callable[[object], int]
mean: Callable[[object], float]

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `Iris`
# 2. Zaimplementuj metody:
#    - `Iris.sum()` - zwracającą sumę numerycznych atrybutów
#    - `Iris.len()` - zwracającą liczbę numerycznych atrybutów
#    - `Iris.mean()` - zwracającą średnią numerycznych atrybutów
# 3. Użyj property `Iris.numeric_values`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `sum()`
# - `len()`
# - `sum() / len()`
# endregion

# Oczekiwany wynik
# >>> result = Iris(5.1, 3.5, 1.4, 0.2, 'setosa')
# >>> result.len()
# 4
# >>> result.sum()
# 10.2
# >>> result.mean()
# 2.55

# Twoje rozwiązanie
class Iris:
    def __init__(self, sl, sw, pl, pw, species):
        self.sepal_length = sl
        self.sepal_width = sw
        self.petal_length = pl
        self.petal_width = pw
        self.species = species

    @property
    def numeric_values(self):
        values = vars(self).values()
        return tuple(x for x in values if isinstance(x, (int,float)))

    def sum(self):
        ...

    def len(self):
        ...

    def mean(self):
        ...

# Run Doctests
run_doctests(verbose=True)
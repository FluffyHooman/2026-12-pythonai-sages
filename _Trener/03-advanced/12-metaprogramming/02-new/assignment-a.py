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

>>> from inspect import isclass

>>> assert isclass(Point), \
'Object `Point` has an invalid type; expected: `class`.'

>>> assert hasattr(Point, '__new__'), \
'Object `Point` has an invalid attribute; expected: to have an attribute `__new__`.'

>>> assert hasattr(Point, '__init__'), \
'Object `Point` has an invalid attribute; expected: to have an attribute `__init__`.'

>>> pt = Point(1, 2)
>>> assert type(pt) is Point
>>> assert pt.x == 1
>>> assert pt.y == 2

>>> pt = Point(1, 2)

>>> type(pt) is Point
True

>>> pt.x == 1
True

>>> pt.y == 2
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Point: type
__new__: Callable[[type, int, int], type]
__init__: Callable[[object, int, int], None]

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `Point` z metodami:
#    - `__new__()` przyjmuje  `x` i `y` i zwraca nową instancję klasy
#    - `__init__()` przyjmuje `x` i `y` i zapisuje je jako atrybuty
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> pt = Point(1, 2)
#
# >>> type(pt) is Point
# True
#
# >>> pt.x == 1
# True
#
# >>> pt.y == 2
# True

# Twoje rozwiązanie
class Point:
    ...

# Run Doctests
run_doctests(verbose=True)
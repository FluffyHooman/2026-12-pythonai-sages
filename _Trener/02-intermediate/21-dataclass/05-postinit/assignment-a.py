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
>>> from dataclasses import is_dataclass

>>> assert isclass(Point), \
'Object `Point` has an invalid type; expected: `class`.'

>>> assert is_dataclass(Point)
>>> assert hasattr(Point, 'x'), \
'Object `Point` has an invalid attribute; expected: to have an attribute `x`.'

>>> assert hasattr(Point, 'y'), \
'Object `Point` has an invalid attribute; expected: to have an attribute `y`.'

>>> Point()
Point(x=0, y=0)

>>> Point(x=0, y=0)
Point(x=0, y=0)

>>> Point(x=1, y=2)
Point(x=1, y=2)

>>> Point(x=-1, y=0)
Traceback (most recent call last):
ValueError: Coordinate cannot be negative

>>> Point(x=0, y=-1)
Traceback (most recent call last):
ValueError: Coordinate cannot be negative
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Point: type
__post_init__: Callable[[object], None]

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Użyj Dataclass do zdefiniowania klasy `Point` z atrybutami:
#    - `x: int` z domyślną wartością `0`
#    - `y: int` z domyślną wartością `0`
# 2. Gdy `x` lub `y` mają wartość ujemną podnieś wyjątek `ValueError('Coordinate cannot be negative')`
# 3. Użyj `dataclass` i walidacji w `__post_init__()`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `raise ValueError('error message')`
# endregion

# Twoje rozwiązanie
@dataclass
class Point:
    x: int = 0
    y: int = 0

# Run Doctests
run_doctests(verbose=True)
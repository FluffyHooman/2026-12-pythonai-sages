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

>>> pt = Point(1, 2, 3)

>>> pt.x, pt.y, pt.z
(1, 2, 3)

>>> pt.notexisting = 10
Traceback (most recent call last):
PermissionError: Cannot set other attributes than x, y, z

>>> pt.x = 10
>>> pt.y = 20
>>> pt.z = 30

>>> pt.x, pt.y, pt.z
(10, 20, 30)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Point: type
__setattr__: Callable[[object, str, int], None]

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Stwórz klasę `Point` z atrybutami `x`, `y`, `z`
# 2. Zablokuj tworzenie nowych atrybutów
#    jeśli nastąpi próba ustawienia atrybutu innego niż `x`, `y`, `z`
#    podnieś `PermissionError('Cannot set other attributes than x, y, z')`
# 3. Zezwól na modyfikowanie wartości `x`, `y`, `z`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> pt = Point(1, 2, 3)
#
# >>> pt.x, pt.y, pt.z
# (1, 2, 3)
#
# >>> pt.notexisting = 10
# Traceback (most recent call last):
# PermissionError: Cannot set other attributes than x, y, z
#
# >>> pt.x = 10
# >>> pt.y = 20
# >>> pt.z = 30
#
# >>> pt.x, pt.y, pt.z
# (10, 20, 30)

# Twoje rozwiązanie
@dataclass
class Point:
    x: int
    y: int
    z: int

# Run Doctests
run_doctests(verbose=True)
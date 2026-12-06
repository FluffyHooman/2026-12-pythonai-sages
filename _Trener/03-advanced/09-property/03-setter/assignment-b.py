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

>>> pt = Point()

>>> pt.position = 1, 2, 3

>>> pt.x == 1
True

>>> pt.y == 2
True

>>> pt.z == 3
True

>>> pt.position = -1, 2, 3
Traceback (most recent call last):
ValueError

>>> pt.position = 1, -2, 3
Traceback (most recent call last):
ValueError

>>> pt.position = 1, 2, -3
Traceback (most recent call last):
ValueError

>>> assert pt.x == 1
>>> assert pt.y == 2
>>> assert pt.z == 3
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Point: type
position: Callable[[object, list|tuple|set], None]

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `Point` z:
#    - Atrybut `x: int`
#    - Atrybut `y: int`
#    - Atrybut `z: int`
#    - Property `position`
# 3. Ustawianie `position` podnosi wyjątek `ValueError` (bez komunikatu błędu)
#    jeżeli którakolwiek wartość jest mniejsza od 0
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> pt = Point()
#
# >>> pt.position = 1, 2, 3
#
# >>> pt.x == 1
# True
#
# >>> pt.y == 2
# True
#
# >>> pt.z == 3
# True
#
# >>> pt.position = -1, 2, 3
# Traceback (most recent call last):
# ValueError
#
# >>> pt.position = 1, -2, 3
# Traceback (most recent call last):
# ValueError
#
# >>> pt.position = 1, 2, -3
# Traceback (most recent call last):
# ValueError

# Twoje rozwiązanie
class Point:
    x: int
    y: int
    z: int

# Run Doctests
run_doctests(verbose=True)
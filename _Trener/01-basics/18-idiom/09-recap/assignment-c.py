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

>>> result = set_position(1, 2)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert result is not None, \
'Function: `set_position` must return a value'

>>> assert type(result) is tuple, \
'Variable `result` has an invalid type; expected: `tuple`.'

>>> assert len(result) == 2, \
'Variable `result` has an invalid length; expected: `2`.'

>>> assert type(result[0]) is int, \
'Function: `set_position` must return a tuple of integers'

>>> assert type(result[1]) is int, \
'Function: `set_position` must return a tuple of integers'

>>> set_position(0, 0)
(0, 0)

>>> set_position(1, 0)
(1, 0)

>>> set_position(0, 1)
(0, 1)

>>> set_position(-1, 0)
(0, 0)

>>> set_position(0, -1)
(0, 0)

>>> set_position(1920, 1080)
(1920, 1080)

>>> set_position(1921, 1080)
(1920, 1080)

>>> set_position(1920, 1081)
(1920, 1080)

>>> set_position(1919, 1080)
(1919, 1080)

>>> set_position(1920, 1079)
(1920, 1079)

>>> set_position(-1, 1081)
(0, 1080)

>>> set_position(1921, -1)
(1920, 0)

>>> set_position(1921, 1081)
(1920, 1080)

>>> set_position(-1, -1)
(0, 0)

>>> set_position(101, 102)
(101, 102)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
set_position: Callable[[int, int], tuple[int, int]]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `set_position() -> tuple[int,int]`
# 2. Funkcja przyjmuje dwa argumenty `x: int` i `y: int`
# 3. Funkcja zwraca krotkę `(x, y)` z wartościami `x` i `y`
#    ograniczonymi do zakresu `0 <= x <= 1920` i `0 <= y <= 1080`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
X_MIN = 0
X_MAX = 1920

Y_MIN = 0
Y_MAX = 1080

# Oczekiwany wynik
# >>> set_position(0, 0)
# (0, 0)
#
# >>> set_position(1, 0)
# (1, 0)
#
# >>> set_position(0, 1)
# (0, 1)
#
# >>> set_position(-1, 0)
# (0, 0)
#
# >>> set_position(0, -1)
# (0, 0)
#
# >>> set_position(1920, 1080)
# (1920, 1080)
#
# >>> set_position(1921, 1080)
# (1920, 1080)
#
# >>> set_position(1920, 1081)
# (1920, 1080)
#
# >>> set_position(1919, 1080)
# (1919, 1080)
#
# >>> set_position(1920, 1079)
# (1920, 1079)
#
# >>> set_position(-1, 1081)
# (0, 1080)
#
# >>> set_position(1921, -1)
# (1920, 0)
#
# >>> set_position(1921, 1081)
# (1920, 1080)
#
# >>> set_position(-1, -1)
# (0, 0)
#
# >>> set_position(101, 102)
# (101, 102)

# Twoje rozwiązanie
def set_position(x, y):
    ...

# Run Doctests
run_doctests(verbose=True)
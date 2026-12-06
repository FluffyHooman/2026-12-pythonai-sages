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

>>> result = signum(1)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert result is not None, \
'Function: `signum` must return a value'

>>> assert type(result) is int, \
'Variable `result` has an invalid type; expected: `int`.'

>>> signum(-10)
-1
>>> signum(-1.0001)
-1
>>> signum(-1.0000)
-1
>>> signum(-0.9999)
-1
>>> signum(-0.0001)
-1

>>> signum(0.0000)
0

>>> signum(0.0001)
1
>>> signum(0.9999)
1
>>> signum(1.0000)
1
>>> signum(1.0001)
1
>>> signum(10)
1
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
signum: Callable[[int|float], int]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `signum() -> int`
#    - Funkcja przyjmuje jeden argument `value: int|float`
#    - Jeśli wartość jest mniejsza niż 0, zwróć -1
#    - Jeśli wartość jest równa 0, zwróć 0
#    - Jeśli wartość jest większa niż 0, zwróć 1
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> signum(-10)
# -1
# >>> signum(-1.0001)
# -1
# >>> signum(-1.0000)
# -1
# >>> signum(-0.9999)
# -1
# >>> signum(-0.0001)
# -1
#
# >>> signum(0.0000)
# 0
#
# >>> signum(0.0001)
# 1
# >>> signum(0.9999)
# 1
# >>> signum(1.0000)
# 1
# >>> signum(1.0001)
# 1
# >>> signum(10)
# 1

# Twoje rozwiązanie
def signum(value):
    ...

# Run Doctests
run_doctests(verbose=True)
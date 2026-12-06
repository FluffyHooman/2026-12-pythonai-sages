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

>>> result = minmax(1)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert result is not None, \
'Function: `minmax` must return a value'

>>> assert type(result) is int, \
'Variable `result` has an invalid type; expected: `int`.'

>>> minmax(-1)
0
>>> minmax(0)
0
>>> minmax(1)
1

>>> minmax(1, minimum=10, maximum=20)
10
>>> minmax(10, minimum=10, maximum=20)
10
>>> minmax(20, minimum=10, maximum=20)
20
>>> minmax(100, minimum=10, maximum=20)
20
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
minmax: Callable[[int], int]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `minmax() -> int` z argumentami:
#    - `value: int`
#    - `minimum: int` wartość minimalna, (domyślnie 0)
#    - `maximum: int` wartość maksymalna, (domyślnie 10)
# 2. Funkcja zwraca wartość ograniczoną do zakresu
#    pomiędzy wartościami `minimum` i `maximum`,
#    tzn. nie może być mniejsza niż `minimum` i nie może być większa niż `maximum`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> minmax(-1)
# 0
# >>> minmax(0)
# 0
# >>> minmax(1)
# 1
#
# >>> minmax(1, minimum=10, maximum=20)
# 10
# >>> minmax(10, minimum=10, maximum=20)
# 10
# >>> minmax(20, minimum=10, maximum=20)
# 20
# >>> minmax(100, minimum=10, maximum=20)
# 20

# Twoje rozwiązanie
def minmax(value, minimum=0, maximum=10):
    ...

# Run Doctests
run_doctests(verbose=True)
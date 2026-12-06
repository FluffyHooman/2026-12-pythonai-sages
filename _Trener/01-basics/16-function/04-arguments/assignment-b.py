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

>>> assert sum_even is not Ellipsis, \
'Variable `sum_even` has an invalid value; assign result of your program to it.'

>>> assert isfunction(sum_even), \
'Object `sum_even` must be a function'

>>> data = [1, 2, 3, 4]
>>> sum_even(data)
6

>>> data = [2, -1, 0, 2]
>>> sum_even(data)
4

>>> data = list(range(0,101))
>>> sum_even(data)
2550
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
even: Callable[[list[int]], int]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `sum_even`:
#    - parametr : lista liczb całkowitych (wymagany)
#    - zwraca: sumę tylko parzystych liczb
# 2. Użyj `even()` do sprawdzenia czy liczba jest parzysta
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
def even(x):
    return x % 2 == 0

# Oczekiwany wynik
# >>> sum_even([1, 2, 3, 4])
# 6
#
# >>> sum_even([2, -1, 0, 2])
# 4

# Twoje rozwiązanie
def sum_even(data):
    ...

# Run Doctests
run_doctests(verbose=True)
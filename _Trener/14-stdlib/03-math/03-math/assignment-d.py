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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> A = [[1, 0],
...      [0, 1]]
>>>
>>> B = [[4, 1],
...      [2, 2]]
>>>
>>> result(A, B)
[[4, 1], [2, 2]]

>>> A = [[1,0,1,0],
...      [0,1,1,0],
...      [3,2,1,0],
...      [4,1,2,0]]
>>>
>>> B = [[4,1],
...      [2,2],
...      [5,1],
...      [2,3]]
>>>
>>> result(A, B)
[[9, 2], [7, 3], [21, 8], [28, 8]]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type matrix = list[list[int]]
result: Callable[[matrix, matrix], matrix]

# endregion

# Treść zadania
# 1. Pomnóż macierze wykorzystując zagnieżdżone pętle `for`
# 2. Nie wykorzystuj żadnej biblioteki, tj.: `numpy`, `pandas`, itp
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - Zero matrix
# - Three nested `for` loops
# endregion

# Twoje rozwiązanie
def result(A, B):
    ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is np.ndarray, \
'Variable `result1` has an invalid type; expected: `np.ndarray`.'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is np.ndarray, \
'Variable `result2` has an invalid type; expected: `np.ndarray`.'

>>> result1
array([[44, 47, 64, 67],
       [ 9, 21, 67, 83],
       [36, 70, 87, 88]])

>>> result2
array([[36, 87, 70, 88],
       [67,  9, 83, 21],
       [44, 47, 64, 67]])
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: np.ndarray
result2: np.ndarray

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Zdefiniuj `result1` z posortowanym `DATA` po kolumnach
# 2. Zdefiniuj `result2` z flipniętym `DATA` po wierszach
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `.sort()` returns `None`
# endregion

# Dane wejściowe
DATA = np.array([[44, 47, 64, 67],
                 [67,  9, 83, 21],
                 [36, 87, 70, 88]])

# Twoje rozwiązanie
result1 = ...
result2 = ...

# Run Doctests
run_doctests(verbose=True)
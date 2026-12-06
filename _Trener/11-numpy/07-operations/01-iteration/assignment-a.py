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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is np.int64 for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `np.int64`.'

>>> result
[np.int64(2), np.int64(4), np.int64(6), np.int64(8)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[int]

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Używając `for` iteruj po `DATA`
# 2. Zdefiniuj `result: list[int]` z liczbami parzystymi z `DATA`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `number % 2 == 0`
# endregion

# Dane wejściowe
DATA = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
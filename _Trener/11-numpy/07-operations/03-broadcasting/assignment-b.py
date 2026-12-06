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

>>> assert type(result_ab) is np.ndarray, \
'Variable `result_ab` has an invalid type; expected: `np.ndarray`.'

>>> assert type(result_ba) is np.ndarray, \
'Variable `result_ba` has an invalid type; expected: `np.ndarray`.'

>>> result_ab
array([[5, 1],
       [2, 3]])

>>> result_ba
array([[5, 1],
       [2, 3]])
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result_ab: np.ndarray
result_ba: np.ndarray

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Dla danych: `a: np.ndarray`, `b: np.ndarray` (patrz sekcja input)
# 2. Dodaj `a` i `b`
# 3. Dodaj `b` i `a`
# 4. Co się stało?
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
a = np.array([[1, 0], [0, 1]])
b = [[4, 1], [2, 2]]

# Twoje rozwiązanie
result_ab = ...
result_ba = ...

# Run Doctests
run_doctests(verbose=True)
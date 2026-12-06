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

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is np.ndarray, \
'Variable `result1` has an invalid type; expected: `np.ndarray`.'

>>> assert type(result2) is np.ndarray, \
'Variable `result2` has an invalid type; expected: `np.ndarray`.'

>>> result1
array([[-1,  0,  1],
       [ 2,  3,  4]])

>>> result2
array([[ True, False,  True],
       [ True,  True,  True]])
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: np.ndarray
result2: np.ndarray

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Dany `DATA: np.ndarray` (patrz sekcja input)
# 2. Przekonwertuj do typu `int` i wynik zapisz jako `result_int`
# 3. Przekonwertuj do typu `bool` i wynik zapisz jako `result_bool`
# 4. Co się stało w każdym z tych kroków?
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = np.array([[-1.1, 0.0, 1.1],
                 [2.2, 3.3, 4.4]])

# Twoje rozwiązanie
result1 = ...
result2 = ...

# Run Doctests
run_doctests(verbose=True)
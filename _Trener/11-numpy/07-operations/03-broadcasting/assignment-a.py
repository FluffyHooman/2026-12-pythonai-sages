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

>>> assert type(result) is np.ndarray, \
'Variable `result` has an invalid type; expected: `np.ndarray`.'

>>> result
array([[ 1.41421356,  2.73205081],
       [45.254834  ,  0.        ]])
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
a: np.ndarray
b: np.ndarray
c: np.ndarray
result: np.ndarray

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Zdefiniuj `a: np.ndarray` z pierwiastkiem kwadratowym każdego elementu `A`
# 2. Zdefiniuj `b: np.ndarray` z pierwiastkiem kwadratowym każdego elementu `B`
# 3. Zdefiniuj `c: np.ndarray` z drugą potęgą (kwadratem) każdego z elementu w `C`
# 4. Dodaj elementy z `a` do `b`
# 5. Przemnóż wynik przez `c`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
A = np.array([[0, 1], [2, 3]], dtype='float')
B = np.array([2, 3], dtype='float')
C = np.array([[1, 1], [4, 0]], dtype='float')

# Twoje rozwiązanie
a = ...
b = ...
c = ...
result = ...

# Run Doctests
run_doctests(verbose=True)
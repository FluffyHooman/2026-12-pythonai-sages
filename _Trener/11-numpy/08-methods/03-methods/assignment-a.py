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
array([[nan, nan, nan],
       [47.,  9., 87.],
       [64., 83., 70.],
       [ 0.,  0.,  0.]])
"""
from doctest import testmod as run_doctests

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Zmień kształt na 3x4
# 2. Wypełnij ostatnią kolumnę zerami (0)
# 3. Transponuj `result`
# 4. Przekonwertuj `result` do float
# 5. Wypełnij pierwszy wiersz `np.nan`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = np.array([[44, 47, 64, 67],
                 [67,  9, 83, 21],
                 [36, 87, 70, 88]])

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
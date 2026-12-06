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

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> result  # doctest: +NORMALIZE_WHITESPACE
{'number of dimensions': 2,
 'number of elements': 6,
 'data type': dtype('float64'),
 'element size': 8,
 'shape': (2, 3),
 'strides': (24, 8)}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, int|tuple[int,...]|np.dtype]

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Zdefiniuj `result: dict` z:
#    - liczbę wymiarów,
#    - liczbę elementów,
#    - typ danych,
#    - rozmiar elementu,
#    - kształt,
#    - przeskoki (strides).
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = np.array([[-1.1, 0.0, 1.1],
                 [2.2, 3.3, 4.4]])

# Twoje rozwiązanie
result = {
    'number of dimensions': ...,
    'number of elements': ...,
    'data type': ...,
    'element size': ...,
    'shape': ...,
    'strides': ...,
}

# Run Doctests
run_doctests(verbose=True)
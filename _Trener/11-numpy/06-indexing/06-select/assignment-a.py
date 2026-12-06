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
array([1024, 1024, 1024, 1024, 1024, 1024,  512,  512,  512,  512,  256,
        256,  256,  256,  256,  128,  128,  128,  128,  128,   64,   32,
         32,   32,   32,   32,   16,   16,   16,   16,   16,   16,    8,
          8,    4,    2,    2,    2,    2,    2])
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: np.ndarray

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Ustaw ziarno losowości na 0
# 2. Wygeneruj `a: np.ndarray` rozmiaru 50x50
# 3. `a` musi zawierać losowe liczby całkowite z zakresu od 0 do 1024 włącznie
# 4. Stwórz `result: np.ndarray` z elementami wybranymi z `a`, które są potęgami dwójki
# 5. Posortuj `result` w kolejności malejącej
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `np.isin(a, b)`
# - `np.flip(a)`
# endregion

# Dane wejściowe
np.random.seed(0)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
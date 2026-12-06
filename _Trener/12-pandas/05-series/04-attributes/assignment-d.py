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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is pd.arrays.ArrowStringArray, \
'Variable `result` has an invalid type; expected: `pd.arrays.ArrowStringArray`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result
<ArrowStringArray>
['Alice', 'Bob', 'Carol', 'Dave', 'Eve', 'Mallory']
Length: 6, dtype: str
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: np.ndarray

# endregion

# Importy
import pandas as pd
import numpy as np

# Treść zadania
# 1. Zdefiniuj zmienną `result` z wartościami `DATA`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = pd.Series(['Alice', 'Bob', 'Carol', 'Dave', 'Eve', 'Mallory'])

# Oczekiwany wynik
# >>> result
# <ArrowStringArray>
# ['Alice', 'Bob', 'Carol', 'Dave', 'Eve', 'Mallory']
# Length: 6, dtype: str

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
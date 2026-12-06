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

>>> assert type(result) is pd.Series, \
'Variable `result` has an invalid type; expected: `pd.Series`.'

>>> assert len(result) == 6, \
'Variable `result` has an invalid length; expected: `6`.'

>>> assert result.dtype == 'str', \
'Series `result` has an invalid dtype; expected: `str`.'

>>> assert result.isnull().any(), \
'Series `result` has an invalid value; at least one value must be `None`'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result
0    Alice
1      Bob
2    Carol
3     Dave
4      Eve
5      NaN
dtype: str
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.Series

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Użyj `DATA`, aby stworzyć `pd.Series`
# 2. Zdefiniuj zmienną `result` z rozwiązaniem
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = ['Alice', 'Bob', 'Carol', 'Dave', 'Eve', None]

# Oczekiwany wynik
# >>> result
# 0    Alice
# 1      Bob
# 2    Carol
# 3     Dave
# 4      Eve
# 5      NaN
# dtype: str

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
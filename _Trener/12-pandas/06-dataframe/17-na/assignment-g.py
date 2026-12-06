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

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result
0    31.0
1    32.0
2    30.9
3    27.7
4    22.4
5    15.0
Name: age, dtype: float64
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.Series

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Zdefiniuj zmienną `result` z
#    dataframe `DATA` z interpolowanymi wartościami w kolumnie `age`
#    (wielomian rzędu 2)
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = pd.DataFrame([
    {'firstname': 'Alice', 'lastname': 'Apricot', 'age': 31},
    {'firstname': 'Bob', 'lastname': 'Blackthorn', 'age': 32},
    {'firstname': 'Carol', 'lastname': 'Corn', 'age': None},
    {'firstname': 'Dave', 'lastname': 'Durian', 'age': None},
    {'firstname': 'Eve', 'lastname': 'Elderberry', 'age': None},
    {'firstname': 'Mallory', 'lastname': 'Melon', 'age': 15},
])

# Oczekiwany wynik
# >>> result
# 0    31.0
# 1    32.0
# 2    30.9
# 3    27.7
# 4    22.4
# 5    15.0
# Name: age, dtype: float64

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
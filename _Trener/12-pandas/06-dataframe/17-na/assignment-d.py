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

>>> assert type(result) is pd.DataFrame, \
'Variable `result` has an invalid type; expected: `pd.DataFrame`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result
  firstname    lastname age
0     Alice     Apricot  31
1       Bob  Blackthorn  32
2     Carol        Corn  32
3      Dave      Durian  32
4       Eve  Elderberry  32
5   Mallory       Melon  15
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Zdefiniuj zmienną `result` z
#    dataframe `DATA` z wartościami w kolumnie `age` wypełnionymi w przód
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = pd.DataFrame([
    {'firstname': 'Alice', 'lastname': 'Apricot', 'age': 31},
    {'firstname': 'Bob', 'lastname': 'Blackthorn', 'age': 32},
    {'firstname': 'Carol', 'lastname': 'Corn', 'age': pd.NA},
    {'firstname': 'Dave', 'lastname': 'Durian', 'age': pd.NA},
    {'firstname': 'Eve', 'lastname': 'Elderberry', 'age': pd.NA},
    {'firstname': 'Mallory', 'lastname': 'Melon', 'age': 15},
])

# Oczekiwany wynik
# >>> result
#   firstname    lastname age
# 0     Alice     Apricot  31
# 1       Bob  Blackthorn  32
# 2     Carol        Corn  32
# 3      Dave      Durian  32
# 4       Eve  Elderberry  32
# 5   Mallory       Melon  15

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
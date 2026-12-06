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

>>> result  # doctest: +NORMALIZE_WHITESPACE
  firstname  lastname    age
0  Alice      Apricot     30
1  Bob        Blackthorn  31
2  Carol      Corn        32
3  Dave       Durian      33
4  Eve        Elderberry  34
5  Mallory    Melon       15
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
from io import StringIO
import pandas as pd

# Treść zadania
# 1. Wczytaj dane `DATA` w formacie Markdown do Pandas DataFrame
# 2. Zdefiniuj zmienną `result` z rozwiązaniem
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `DataFrame.read_table()`
# - `delimiter=r'\s*\|\s*'`
# - `engine='python'`
# - `skiprows=3`
# - `usecols=[1, 2, 3]`
# - `names=['firstname', 'lastname', 'age']`
# endregion

# Dane wejściowe
DATA = """
| firstname | lastname   | age |
|-----------|------------|-----|
| Alice     | Apricot    | 30  |
| Bob       | Blackthorn | 31  |
| Carol     | Corn       | 32  |
| Dave      | Durian     | 33  |
| Eve       | Elderberry | 34  |
| Mallory   | Melon      | 15  |
"""

# Oczekiwany wynik
# >>> result
#   firstname  lastname    age
# 0  Alice      Apricot     30
# 1  Bob        Blackthorn  31
# 2  Carol      Corn        32
# 3  Dave       Durian      33
# 4  Eve        Elderberry  34
# 5  Mallory    Melon       15

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
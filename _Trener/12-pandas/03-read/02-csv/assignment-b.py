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

>>> result.dtypes  # doctest: +NORMALIZE_WHITESPACE
firstname               str
lastname                str
age                   int64
email                   str
lastlogin    datetime64[us]
is_active              bool
groups                  str
dtype: object

>>> result  # doctest: +NORMALIZE_WHITESPACE
  firstname    lastname  age                email  lastlogin  is_active              groups
0     Alice     Apricot   30    alice@example.com 2000-01-01       True         users;staff
1       Bob  Blackthorn   31      bob@example.com 2000-01-02       True         users;staff
2     Carol        Corn   32    carol@example.com 2000-01-03       True               users
3      Dave      Durian   33     dave@example.org 2000-01-04       True               users
4       Eve  Elderberry   34      eve@example.org 2000-01-05       True  users;staff;admins
5   Mallory       Melon   15  mallory@example.net        NaT      False                 NaN
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Wczytaj dane `DATA` w formacie CSV do Pandas DataFrame
# 2. Sparsuj daty w kolumnie "lastlogin"
# 3. Zdefiniuj zmienną `result` z rozwiązaniem
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `DataFrame.read_csv(parse_dates=...)`
# endregion

# Dane wejściowe
DATA = 'https://python3.info/_static/example.csv'

# Oczekiwany wynik
# >>> result
#   firstname    lastname  age                email  lastlogin  is_active              groups
# 0     Alice     Apricot   30    alice@example.com 2000-01-01       True         users;staff
# 1       Bob  Blackthorn   31      bob@example.com 2000-01-02       True         users;staff
# 2     Carol        Corn   32    carol@example.com 2000-01-03       True               users
# 3      Dave      Durian   33     dave@example.org 2000-01-04       True               users
# 4       Eve  Elderberry   34      eve@example.org 2000-01-05       True  users;staff;admins
# 5   Mallory       Melon   15  mallory@example.net        NaT      False                 NaN

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
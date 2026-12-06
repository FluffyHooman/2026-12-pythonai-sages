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

>>> assert type(result) is pd.DataFrame, \
'Variable `result` has an invalid type; expected: `pd.DataFrame`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result.convert_dtypes()  # doctest: +NORMALIZE_WHITESPACE
  firstname    lastname  group1_gid group1_name  group2_gid group2_name  group3_gid group3_name
0     Alice     Apricot           1       users           2       staff        <NA>        <NA>
1       Bob  Blackthorn           1       users           2       staff        <NA>        <NA>
2     Carol        Corn           1       users        <NA>        <NA>        <NA>        <NA>
3      Dave      Durian           1       users        <NA>        <NA>        <NA>        <NA>
4       Eve  Elderberry           1       users           2       staff           3      admins
5   Mallory       Melon        <NA>        <NA>        <NA>        <NA>        <NA>        <NA>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Przekonwertuj `DATA` do formatu z jedną kolumną dla każdego atrybutu, np:
#    - `group1_year`, `group2_year`,
#    - `group1_name`, `group2_name`
# 2. Zwróć uwagę, że enumeracja zaczyna się od jeden
# 3. Przekonwertuj dane do `result: pd.DataFrame`
# 4. Przekonwertuj dane w `group1_gid` i `group2_gid` do `int`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict.pop()`
# - `enumerate(start=1)`
# - `column_name = f'group{i}_{field}'`
# - `pd.DataFrame()`
# endregion

# Dane wejściowe
DATA = [
    {"firstname": "Alice", "lastname": "Apricot", "groups": [
        {"gid": 1, "name": "users"},
        {"gid": 2, "name": "staff"},
    ]},

    {"firstname": "Bob", "lastname": "Blackthorn", "groups": [
        {"gid": 1, "name": "users"},
        {"gid": 2, "name": "staff"},
    ]},

    {"firstname": "Carol", "lastname": "Corn", "groups": [
        {"gid": 1, "name": "users"},
    ]},

    {"firstname": "Dave", "lastname": "Durian", "groups": [
        {"gid": 1, "name": "users"},
    ]},

    {"firstname": "Eve", "lastname": "Elderberry", "groups": [
        {"gid": 1, "name": "users"},
        {"gid": 2, "name": "staff"},
        {"gid": 3, "name": "admins"},
    ]},

    {"firstname": "Mallory", "lastname": "Melon", "groups": []},
]

# Oczekiwany wynik
# >>> result
#   firstname    lastname  group1_gid group1_name  group2_gid group2_name  group3_gid group3_name
# 0     Alice     Apricot           1       users           2       staff        <NA>        <NA>
# 1       Bob  Blackthorn           1       users           2       staff        <NA>        <NA>
# 2     Carol        Corn           1       users        <NA>        <NA>        <NA>        <NA>
# 3      Dave      Durian           1       users        <NA>        <NA>        <NA>        <NA>
# 4       Eve  Elderberry           1       users           2       staff           3      admins
# 5   Mallory       Melon        <NA>        <NA>        <NA>        <NA>        <NA>        <NA>

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
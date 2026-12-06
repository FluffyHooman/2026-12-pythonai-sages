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

>>> from pprint import pprint

>>> result = list(result)
>>> assert type(result) is list
>>> assert len(result) > 0
>>> assert all(type(x) is dict for x in result)

>>> pprint(result, width=200, sort_dicts=False)
[{'firstname': 'Alice', 'lastname': 'Apricot', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff'},
 {'firstname': 'Bob', 'lastname': 'Blackthorn', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff'},
 {'firstname': 'Carol', 'lastname': 'Corn', 'group1_gid': 1, 'group1_name': 'users'},
 {'firstname': 'Dave', 'lastname': 'Durian', 'group1_gid': 1, 'group1_name': 'users'},
 {'firstname': 'Eve', 'lastname': 'Elderberry', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff', 'group3_gid': 3, 'group3_name': 'admins'},
 {'firstname': 'Mallory', 'lastname': 'Melon'}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: map

# endregion

# Importy
from itertools import starmap
from functools import reduce
from operator import or_

# Treść zadania
# 1. Przekonwertuj `DATA` do formatu z jedną kolumną dla każdego atrybutu, np:
#    - `group1_gid`, `group2_gid`,
#    - `group1_name`, `group2_name`
# 2. Zwróć uwagę, że enumeracja zaczyna się od jeden
# 3. Zbierz dane do `result: map`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `itertools.starmap()`
# - `functools.reduce()`
# - `operator.or_`
# - `dict.get()`
# - `enumerate(iterable, start)`
# - `reduce(func, iterable, {})`
# - `dict | dict`
# - `map()`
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
# [{'firstname': 'Alice', 'lastname': 'Apricot', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff'},
#  {'firstname': 'Bob', 'lastname': 'Blackthorn', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff'},
#  {'firstname': 'Carol', 'lastname': 'Corn', 'group1_gid': 1, 'group1_name': 'users'},
#  {'firstname': 'Dave', 'lastname': 'Durian', 'group1_gid': 1, 'group1_name': 'users'},
#  {'firstname': 'Eve', 'lastname': 'Elderberry', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff', 'group3_gid': 3, 'group3_name': 'admins'},
#  {'firstname': 'Mallory', 'lastname': 'Melon'}]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
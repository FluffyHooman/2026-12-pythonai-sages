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

>>> result = open(FILE).read()
>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> from os import remove
>>> remove(FILE)

>>> print(result)
"firstname","group1_gid","group1_name","group2_gid","group2_name","group3_gid","group3_name","lastname"
"Alice","1","users","2","staff","","","Apricot"
"Bob","1","users","2","staff","","","Blackthorn"
"Carol","1","users","","","","","Corn"
"Dave","1","users","","","","","Durian"
"Eve","1","users","2","staff","3","admins","Elderberry"
"Mallory","","","","","","","Melon"
<BLANKLINE>
"""
from doctest import testmod as run_doctests

# endregion

# Importy
import csv

# Treść zadania
# 1. Przekonwertuj `DATA` do formatu z jedną kolumną dla każdego atrybutu, np:
#    - `mission1_year`, `mission2_year`,
#    - `mission1_name`, `mission2_name`
# 2. Zwróć uwagę, że enumeracja zaczyna się od jeden
# 3. Posortuj `fieldnames`
# 4. Zapisz dane do `FILE`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
FILE = r'_temporary.csv'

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
# "firstname","group1_gid","group1_name","group2_gid","group2_name","group3_gid","group3_name","lastname"
# "Alice","1","users","2","staff","","","Apricot"
# "Bob","1","users","2","staff","","","Blackthorn"
# "Carol","1","users","","","","","Corn"
# "Dave","1","users","","","","","Durian"
# "Eve","1","users","2","staff","3","admins","Elderberry"
# "Mallory","","","","","","","Melon"
# <BLANKLINE>

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
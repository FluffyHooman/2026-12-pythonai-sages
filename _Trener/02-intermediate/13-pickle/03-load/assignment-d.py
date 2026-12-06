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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is dict for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `dict`.'

>>> from pprint import pprint
>>> pprint(result, width=79, sort_dicts=False)
[{'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30},
 {'firstname': 'Bob', 'lastname': 'Blackthorn', 'age': 31},
 {'firstname': 'Carol', 'lastname': 'Corn', 'age': 32},
 {'firstname': 'Dave', 'lastname': 'Durian', 'age': 33},
 {'firstname': 'Eve', 'lastname': 'Elderberry', 'age': 34},
 {'firstname': 'Mallory', 'lastname': 'Melon', 'age': 15}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
type row = dict[str,str|int]
result: list[row]

# endregion

# Importy
import pickle

# Treść zadania
# 1. Zdefiniuj `result: list[dict]` z zdeserializowanymi danymi z `DATA`
# 2. Użyj modułu `pickle`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = (
    b'\x80\x04'
    b'\x95\xcd'
    b'\x00\x00\x00\x00\x00\x00\x00'
    b']\x94(}\x94('
    b'\x8c\tfirstname\x94\x8c\x05Alice\x94'
    b'\x8c\x08lastname\x94\x8c\x07Apricot\x94'
    b'\x8c\x03age\x94K\x1eu}\x94(h\x02'
    b'\x8c\x03Bob\x94h\x04\x8c\nBlackthorn\x94h\x06K\x1fu}\x94(h\x02'
    b'\x8c\x05Carol\x94h\x04\x8c\x04Corn\x94h\x06K u}\x94(h\x02'
    b'\x8c\x04Dave\x94h\x04\x8c\x06Durian\x94h\x06K!u}\x94(h\x02'
    b'\x8c\x03Eve\x94h\x04\x8c\nElderberry\x94h\x06K"u}\x94(h\x02'
    b'\x8c\x07Mallory\x94h\x04\x8c\x05Melon\x94h\x06K\x0f'
    b'ue.'
)

# Oczekiwany wynik
# >>> result
# [{'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30},
#  {'firstname': 'Bob', 'lastname': 'Blackthorn', 'age': 31},
#  {'firstname': 'Carol', 'lastname': 'Corn', 'age': 32},
#  {'firstname': 'Dave', 'lastname': 'Durian', 'age': 33},
#  {'firstname': 'Eve', 'lastname': 'Elderberry', 'age': 34},
#  {'firstname': 'Mallory', 'lastname': 'Melon', 'age': 15}]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
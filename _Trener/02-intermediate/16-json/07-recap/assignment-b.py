#!/usr/bin/env python3

# region <kliknij tutaj aby pokazać testy, importy i typy>

# Licencja
# - Copyright 2025, Matt Harasymczuk <matt@python3.info>
# - This code can be used only for learning by humans
# - This code cannot be user for teaching others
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

>>> from os import remove
 >>> remove(FILE)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert len(result) > 0, \
'Variable `result` has an invalid length; expected more than zero elements.'

>>> assert all(type(x) is tuple for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `tuple`.'

>>> from pprint import pprint
>>> pprint(result)
[('age', 'firstname', 'lastname'),
 (30, 'Alice', 'Apricot'),
 (31, 'Bob', 'Blackthorn'),
 (32, 'Carol', 'Corn'),
 (33, 'Dave', 'Durian'),
 (34, 'Eve', 'Elderberry'),
 (15, 'Mallory', 'Melon')]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[tuple]

# endregion

# Importy
import json

# Treść zadania
# 1. Odczytaj dane z pliku `FILE`
# 2. Odserializuj dane z formatu JSON
# 3. Przekonwertuj dane z `list[dict]` to `list[tuple]`
# 4. Użyj modułu `json`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `with open(mode='rt') as file:`
# - `json.load()`
# - `dict.keys()`
# - `dict.values()`
# - `tuple()`
# - `list.append()`
# - `list.extend()`
# endregion

# Dane wejściowe
FILE = r'_temporary.json'

with open(FILE, mode='wt') as file:
    file.write("""[
        {"firstname": "Alice", "lastname": "Apricot", "age": 30},
        {"firstname": "Bob", "lastname": "Blackthorn", "age": 31},
        {"firstname": "Carol", "lastname": "Corn", "age": 32},
        {"firstname": "Dave", "lastname": "Durian", "age": 33},
        {"firstname": "Eve", "lastname": "Elderberry", "age": 34},
        {"firstname": "Mallory", "lastname": "Melon", "age": 15}
    ]""")

# Oczekiwany wynik
# >>> result
# [('age', 'firstname', 'lastname'),
#  (30, 'Alice', 'Apricot'),
#  (31, 'Bob', 'Blackthorn'),
#  (32, 'Carol', 'Corn'),
#  (33, 'Dave', 'Durian'),
#  (34, 'Eve', 'Elderberry'),
#  (15, 'Mallory', 'Melon')]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
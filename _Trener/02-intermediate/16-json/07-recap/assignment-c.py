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
 (None, 'Alice', 'Apricot'),
 (31, 'Bob', None),
 (32, None, 'Corn'),
 (None, 'Dave', 'Durian'),
 (34, 'Eve', None),
 (None, 'Mallory', None)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[tuple]

# endregion

# Importy
import json

# Treść zadania
# 1. Zserializuj dane ze zmiennej `DATA`
# 2. Przekonwertuj dane z `list[dict]` to `list[tuple]`
# 3. Add posortowany nagłówek jako pierwszą linię
# 4. Wypełnij brakujące dane wartością `None`
# 5. Użyj modułu `json`
# 6. Wynik zapisz do pliku `FILE`
# 7. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `with open(mode='rt') as file:`
# - `json.load()`
# - `dict.keys()`
# - `dict.values()`
# - `dict.get(default=None)`
# - `dict comprehension`
# - `tuple()`
# - `set()`
# - `set.update()`
# - `set.add()`
# - `sorted()`
# - `list.append()`
# - `list.extend()`
# endregion

# Dane wejściowe
FILE = r'_temporary.json'

with open(FILE, mode='wt') as file:
    file.write("""[
        {"firstname": "Alice", "lastname": "Apricot"},
        {"firstname": "Bob", "age": 31},
        {"lastname": "Corn", "age": 32},
        {"firstname": "Dave", "lastname": "Durian"},
        {"firstname": "Eve", "age": 34},
        {"firstname": "Mallory"}
]""")

# Oczekiwany wynik
# >>> result
# [('age', 'firstname', 'lastname'),
#  (None, 'Alice', 'Apricot'),
#  (31, 'Bob', None),
#  (32, None, 'Corn'),
#  (None, 'Dave', 'Durian'),
#  (34, 'Eve', None),
#  (None, 'Mallory', None)]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
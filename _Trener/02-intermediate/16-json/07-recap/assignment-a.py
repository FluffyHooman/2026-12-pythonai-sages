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
>>> result = open(FILE).read()
>>> remove(FILE)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> assert len(result) > 0, \
'Variable `result` has an invalid length; expected more than zero elements.'

>>> from pprint import pprint
>>> pprint(result, width=79)
('[{"firstname": "Alice", "lastname": "Apricot", "age": 30}, {"firstname": '
 '"Bob", "lastname": "Blackthorn", "age": 31}, {"firstname": "Carol", '
 '"lastname": "Corn", "age": 32}, {"firstname": "Dave", "lastname": "Durian", '
 '"age": 33}, {"firstname": "Eve", "lastname": "Elderberry", "age": 34}, '
 '{"firstname": "Mallory", "lastname": "Melon", "age": 15}]')
"""
from doctest import testmod as run_doctests

# endregion

# Importy
import json

# Treść zadania
# 1. Zserializuj dane ze zmiennej `DATA`
# 2. Przekonwertuj dane z `list[tuple]` to `list[dict]`
# 3. Użyj modułu `json`
# 4. Wynik zapisz do pliku `FILE`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `with open(mode='wt') as file:`
# - `json.dump()`
# - `dict(zip(header,row))`
# endregion

# Dane wejściowe
FILE = '_temporary.json'

DATA = [
    ('firstname', 'lastname', 'age'),
    ('Alice', 'Apricot', 30),
    ('Bob', 'Blackthorn', 31),
    ('Carol', 'Corn', 32),
    ('Dave', 'Durian', 33),
    ('Eve', 'Elderberry', 34),
    ('Mallory', 'Melon', 15),
]

header, *rows = DATA

# Oczekiwany wynik
# >>> result
# [{"firstname": "Alice", "lastname": "Apricot", "age": 30},
#  {"firstname": "Bob", "lastname": "Blackthorn", "age": 31},
#  {"firstname": "Carol", "lastname": "Corn", "age": 32},
#  {"firstname": "Dave", "lastname": "Durian", "age": 33},
#  {"firstname": "Eve", "lastname": "Elderberry", "age": 34},
#  {"firstname": "Mallory", "lastname": "Melon", "age": 15}]

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
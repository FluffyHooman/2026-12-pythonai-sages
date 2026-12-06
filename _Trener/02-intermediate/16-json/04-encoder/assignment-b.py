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

>>> from inspect import isclass
>>> assert isclass(Encoder), \
'Encoder must be a class'

>>> assert issubclass(Encoder, json.JSONEncoder), \
'Encoder must inherit from `json.JSONEncoder`'

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> from pprint import pprint
>>> pprint(result)
('[{"firstname": "Alice", "lastname": "Apricot", "lastlogin": "2000-01-01"}, '
 '{"firstname": "Bob", "lastname": "Blackthorn", "lastlogin": "2000-01-02"}, '
 '{"firstname": "Carol", "lastname": "Corn", "lastlogin": "2000-01-03"}, '
 '{"firstname": "Dave", "lastname": "Durian", "lastlogin": "2000-01-04"}, '
 '{"firstname": "Eve", "lastname": "Elderberry", "lastlogin": "2000-01-05"}, '
 '{"firstname": "Mallory", "lastname": "Melon", "lastlogin": null}]')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
import json
from datetime import date, datetime

# Treść zadania
# 1. Zserializuj dane ze zmiennej `DATA`
# 2. Użyj modułu `json` i enkodera klasy
# 3. Wynik zapisz do zmiennej `result`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `json.dumps(default=...)`
# - `isinstance(obj, date|datetime)`
# - `date.toisoformat()`
# - `datetime.toisoformat()`
# endregion

# Dane wejściowe
DATA = [
    {'firstname': 'Alice', 'lastname': 'Apricot', 'lastlogin': date(2000, 1, 1)},
    {'firstname': 'Bob', 'lastname': 'Blackthorn', 'lastlogin': date(2000, 1, 2)},
    {'firstname': 'Carol', 'lastname': 'Corn', 'lastlogin': date(2000, 1, 3)},
    {'firstname': 'Dave', 'lastname': 'Durian', 'lastlogin': date(2000, 1, 4)},
    {'firstname': 'Eve', 'lastname': 'Elderberry', 'lastlogin': date(2000, 1, 5)},
    {'firstname': 'Mallory', 'lastname': 'Melon', 'lastlogin': None},
]

# Oczekiwany wynik
# >>> result
# [{"firstname": "Alice", "lastname": "Apricot", "lastlogin": "2000-01-01"},
# {"firstname": "Bob", "lastname": "Blackthorn", "lastlogin": "2000-01-02"},
# {"firstname": "Carol", "lastname": "Corn", "lastlogin": "2000-01-03"},
# {"firstname": "Dave", "lastname": "Durian", "lastlogin": "2000-01-04"},
# {"firstname": "Eve", "lastname": "Elderberry", "lastlogin": "2000-01-05"},
# {"firstname": "Mallory", "lastname": "Melon", "lastlogin": null}]

# Twoje rozwiązanie
class Encoder:
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)
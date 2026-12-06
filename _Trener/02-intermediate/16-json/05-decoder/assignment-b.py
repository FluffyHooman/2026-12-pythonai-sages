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
>>> assert isclass(Decoder), \
'Decoder must be a class'

>>> assert issubclass(Decoder, json.JSONDecoder), \
'Decoder must inherit from `json.JSONDecoder`'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert len(result) > 0, \
'Variable `result` has an invalid length; expected more than zero elements.'

>>> from pprint import pprint
>>> pprint(result, width=120, sort_dicts=False)
[{'firstname': 'Alice', 'lastname': 'Apricot', 'lastlogin': datetime.date(2000, 1, 1)},
 {'firstname': 'Bob', 'lastname': 'Blackthorn', 'lastlogin': datetime.date(2000, 1, 2)},
 {'firstname': 'Carol', 'lastname': 'Corn', 'lastlogin': datetime.date(2000, 1, 3)},
 {'firstname': 'Dave', 'lastname': 'Durian', 'lastlogin': datetime.date(2000, 1, 4)},
 {'firstname': 'Eve', 'lastname': 'Elderberry', 'lastlogin': datetime.date(2000, 1, 5)},
 {'firstname': 'Mallory', 'lastname': 'Melon', 'lastlogin': None}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, str|date]

# endregion

# Importy
import json
from datetime import date

# Treść zadania
# 1. Zdeserializuj dane ze zmiennej `DATA`
# 2. Użyj modułu `json` i enkodera klasy
# 3. Wynik zapisz do zmiennej `result`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `json.loads(object_hook=...)`
# - `dict.items()`
# - `datetime.fromisoformat()`
# - `date.fromisoformat()`
# - `super().__init__(object_hook=...)`
# endregion

# Dane wejściowe
DATA = """[
    {"firstname": "Alice", "lastname": "Apricot", "lastlogin": "2000-01-01"},
    {"firstname": "Bob", "lastname": "Blackthorn", "lastlogin": "2000-01-02"},
    {"firstname": "Carol", "lastname": "Corn", "lastlogin": "2000-01-03"},
    {"firstname": "Dave", "lastname": "Durian", "lastlogin": "2000-01-04"},
    {"firstname": "Eve", "lastname": "Elderberry", "lastlogin": "2000-01-05"},
    {"firstname": "Mallory", "lastname": "Melon", "lastlogin": null}
]"""

# Oczekiwany wynik
# >>> result
# [{'firstname': 'Alice', 'lastname': 'Apricot', 'lastlogin': datetime.date(2000, 1, 1)},
#  {'firstname': 'Bob', 'lastname': 'Blackthorn', 'lastlogin': datetime.date(2000, 1, 2)},
#  {'firstname': 'Carol', 'lastname': 'Corn', 'lastlogin': datetime.date(2000, 1, 3)},
#  {'firstname': 'Dave', 'lastname': 'Durian', 'lastlogin': datetime.date(2000, 1, 4)},
#  {'firstname': 'Eve', 'lastname': 'Elderberry', 'lastlogin': datetime.date(2000, 1, 5)},
#  {'firstname': 'Mallory', 'lastname': 'Melon', 'lastlogin': None}]

# Twoje rozwiązanie
class Decoder:
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)
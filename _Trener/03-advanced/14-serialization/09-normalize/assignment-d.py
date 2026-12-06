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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> print(result)  # doctest: +NORMALIZE_WHITESPACE
[{'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30},
 {'firstname': 'Bob', 'lastname': 'Blackthorn', 'age': 31},
 {'firstname': 'Carol', 'lastname': 'Corn', 'age': 32},
 {'firstname': 'Dave', 'lastname': 'Durian', 'age': 33},
 {'firstname': 'Eve', 'lastname': 'Elderberry', 'age': 34},
 {'firstname': 'Mallory', 'lastname': 'Melon', 'age': 15}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type Types = list[dict[str,type]]
type Data = list[dict[str,str]]
type Return = list[dict[str,str|int]]
normalize: Callable[[Types, Data], Return]

# endregion

# Treść zadania
# 1. Znormalizuj ``DATA`` zgodnie ze ``TYPES``
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `[x for x in data]`
# - `str.join()`
# endregion

# Dane wejściowe
DATA = [
    {'firstname': 'Alice', 'lastname': 'Apricot', 'age': '30'},
    {'firstname': 'Bob', 'lastname': 'Blackthorn', 'age': '31'},
    {'firstname': 'Carol', 'lastname': 'Corn', 'age': '32'},
    {'firstname': 'Dave', 'lastname': 'Durian', 'age': '33'},
    {'firstname': 'Eve', 'lastname': 'Elderberry', 'age': '34'},
    {'firstname': 'Mallory', 'lastname': 'Melon', 'age': '15'},
]

TYPES = [
    {'firstname': str, 'lastname': str, 'age': int},
    {'firstname': str, 'lastname': str, 'age': int},
    {'firstname': str, 'lastname': str, 'age': int},
    {'firstname': str, 'lastname': str, 'age': int},
    {'firstname': str, 'lastname': str, 'age': int},
    {'firstname': str, 'lastname': str, 'age': int},
]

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
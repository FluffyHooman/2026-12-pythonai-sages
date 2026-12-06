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

>>> assert all(type(x) is tuple for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `tuple`.'

>>> from pprint import pprint
>>> pprint(result, width=79, sort_dicts=False)
[('firstname', 'lastname', 'age'),
 ('Alice', 'Apricot', 30),
 ('Bob', 'Blackthorn', 31),
 ('Carol', 'Corn', 32),
 ('Dave', 'Durian', 33),
 ('Eve', 'Elderberry', 34),
 ('Mallory', 'Melon', 15)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
type header = tuple[str,str,str]
type row = tuple[str,str,int]
result: list[header|row]

# endregion

# Importy
import pickle

# Treść zadania
# 1. Zdefiniuj `result: list[tuple]` z zdeserializowanymi danymi z `DATA`
# 2. Użyj modułu `pickle`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = (
    b'\x80\x04'
    b'\x95\xa5'
    b'\x00\x00\x00\x00\x00\x00\x00'
    b']\x94('
    b'\x8c\tfirstname\x94\x8c\x08lastname\x94\x8c\x03age\x94\x87\x94'
    b'\x8c\x05Alice\x94\x8c\x07Apricot\x94K\x1e\x87\x94'
    b'\x8c\x03Bob\x94\x8c\nBlackthorn\x94K\x1f\x87\x94'
    b'\x8c\x05Carol\x94\x8c\x04Corn\x94K \x87\x94'
    b'\x8c\x04Dave\x94\x8c\x06Durian\x94K!\x87\x94'
    b'\x8c\x03Eve\x94\x8c\nElderberry\x94K"\x87\x94'
    b'\x8c\x07Mallory\x94\x8c\x05Melon\x94K\x0f\x87\x94'
    b'e.'
)

# Oczekiwany wynik
# [('firstname', 'lastname', 'age'),
#  ('Alice', 'Apricot', 30),
#  ('Bob', 'Blackthorn', 31),
#  ('Carol', 'Corn', 32),
#  ('Dave', 'Durian', 33),
#  ('Eve', 'Elderberry', 34),
#  ('Mallory', 'Melon', 15)]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
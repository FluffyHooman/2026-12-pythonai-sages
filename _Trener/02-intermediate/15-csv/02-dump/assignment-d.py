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
age,firstname,lastname
30,Alice,Apricot
31,Bob,Blackthorn
32,Carol,Corn
33,Dave,Durian
34,Eve,Elderberry
15,Mallory,Melon
<BLANKLINE>
"""
from doctest import testmod as run_doctests

# endregion

# Importy
import csv

# Treść zadania
# 1. Zapisz dane `DATA` do `FILE` w formacie CSV
# 2. Użyj wbudowanego modułu `csv`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `sorted()`
# - `dict.keys()`
# - `csv.DictWriter()`
# endregion

# Dane wejściowe
FILE = r'_temporary.csv'

DATA = [
    {'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30},
    {'firstname': 'Bob', 'lastname': 'Blackthorn', 'age': 31},
    {'firstname': 'Carol', 'lastname': 'Corn', 'age': 32},
    {'firstname': 'Dave', 'lastname': 'Durian', 'age': 33},
    {'firstname': 'Eve', 'lastname': 'Elderberry', 'age': 34},
    {'firstname': 'Mallory', 'lastname': 'Melon', 'age': 15},
]

# Oczekiwany wynik
# >>> result
# age,firstname,lastname
# 30,Alice,Apricot
# 31,Bob,Blackthorn
# 32,Carol,Corn
# 33,Dave,Durian
# 34,Eve,Elderberry
# 15,Mallory,Melon
# <BLANKLINE>

# Twoje rozwiązanie
with open(FILE, mode='wt', newline='\n') as file:
    ...

# Run Doctests
run_doctests(verbose=True)
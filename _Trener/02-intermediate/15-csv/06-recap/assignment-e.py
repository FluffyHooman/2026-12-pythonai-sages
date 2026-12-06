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
"age","firstname","lastname"
"","Alice","Apricot"
"31","Bob",""
"","Carol","Corn"
"33","","Durian"
"34","Eve",""
"15","","Mallory"
<BLANKLINE>
"""
from doctest import testmod as run_doctests

# endregion

# Importy
import csv

# Treść zadania
# 1. Za pomocą `csv.DictWriter()` zapisz dane o zmiennej strukturze do `FILE`
# 2. `fieldnames` musi być generowane automatycznie na podstawie `DATA`
# 3. Wymagania niefunkcjonalne:
#    - Wszystkie pola muszą być otoczone znakiem cudzysłowu `"`
#    - Użyj `,` do oddzielenia kolumn
#    - Użyj kodowania `utf-8`
#    - Użyj zakończenia linii Unix `\n`
#    - Posortuj `fieldnames` używając `sorted()`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
FILE = r'_temporary.csv'

DATA = [
    {'firstname': 'Alice', 'lastname': 'Apricot'},
    {'firstname': 'Bob', 'age': 31},
    {'lastname': 'Corn', 'firstname': 'Carol'},
    {'lastname': 'Durian', 'age': 33},
    {'age': 34, 'firstname': 'Eve'},
    {'age': 15, 'lastname': 'Mallory', },
]

# Oczekiwany wynik
# >>> result
# "age","firstname","lastname"
# "","Alice","Apricot"
# "31","Bob",""
# "","Carol","Corn"
# "33","","Durian"
# "34","Eve",""
# "15","","Mallory"
# <BLANKLINE>

# Twoje rozwiązanie
with open(FILE, mode='wt', encoding='utf-8') as file:
    ...

# Run Doctests
run_doctests(verbose=True)
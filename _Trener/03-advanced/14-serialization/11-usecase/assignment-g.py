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

>>> dump(DATA, file=FILE)
>>> result = open(FILE).read()

>>> from os import remove
>>> remove(FILE)

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> assert result != '', \
'File content is empty'

>>> print(result)
"age","firstname","lastname"
"30","Alice","Apricot"
"31","Bob","Blackthorn"
"32","Carol","Corn"
"33","Dave","Durian"
"34","Eve","Elderberry"
"15","Mallory","Melon"
<BLANKLINE>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
dump: Callable[[list[dict[str, float]], str], None]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `dump()`:
#    - Argument: `data: list[dict]`, `file: str`
#    - Zwraca: `None`
#    - Funkcja zapisuje `data` do `file` w formacie CSV
#    - Dodaj znaki cudzysłowu do wartości
#    - Posortuj header
# 2. Wymagania niefunkcjonalne:
#    - Nie używaj `import` ani żadnych modułów
#    - Quotechar: `"`
#    - Quoting: zawsze
#    - Field Separator: `,`
#    - Lineseparator: `\n`
#    - Posortuj `fieldnames`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `sorted()`
# - `str.join()`
# - `dict.get(..., default)`
# endregion

# Dane wejściowe
FILE = '_temporary.csv'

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
# "age","firstname","lastname"
# "30","Alice","Apricot"
# "31","Bob","Blackthorn"
# "32","Carol","Corn"
# "33","Dave","Durian"
# "34","Eve","Elderberry"
# "15","Mallory","Melon"
# <BLANKLINE>

# Twoje rozwiązanie
def dump(data, file):
    ...

# Run Doctests
run_doctests(verbose=True)
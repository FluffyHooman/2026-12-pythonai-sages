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

>>> assert all(type(x) is dict for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `dict`.'

>>> from pprint import pprint
>>> pprint(result, sort_dicts=False, width=79)
[{'age': '30', 'firstname': 'Alice', 'lastname': 'Apricot'},
 {'age': '31', 'firstname': 'Bob', 'lastname': 'Blackthorn'},
 {'age': '32', 'firstname': 'Carol', 'lastname': 'Corn'},
 {'age': '33', 'firstname': 'Dave', 'lastname': 'Durian'},
 {'age': '34', 'firstname': 'Eve', 'lastname': 'Elderberry'},
 {'age': '15', 'firstname': 'Mallory', 'lastname': 'Melon'}]

>>> from os import remove
>>> remove(FILE)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = list[object]
loads: Callable[[str,...], data]
result: data

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `load()`, która deserializuje z pliku do list[object]:
#    - Argument: `filename: str`
#    - Zwraca: `list[dict]`
# 2. Zdefiniuj `result: list[object]` z wynikiem funkcji `dumps()` dla `DATA`
# 3. Wymagania niefunkcjonalne:
#    - Nie używaj `import` ani żadnych modułów
#    - Nie konwertuj liczb do `int` lub `float`, pozostaw je jako `str`
#    - Quoting: żadne
#    - Field Separator: `,`
#    - Record Separator: `;`
#    - Plik kończy się pustą linią
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `[x for x in data]`
# - `tuple()`
# - `str.split()`
# - `dict()`
# - `zip()`
# endregion

# Dane wejściowe
DATA = 'age,firstname,lastname;30,Alice,Apricot;31,Bob,Blackthorn;32,Carol,Corn;33,Dave,Durian;34,Eve,Elderberry;15,Mallory,Melon'
FILE = '_temporary.dat'

with open(FILE, mode='wt', encoding='utf-8') as file:
    file.write(DATA)

def loads(string, /, *, fieldseparator=',', recordseparator=';'):
    records = string.split(recordseparator)
    keys, *values = [record.split(fieldseparator) for record in records]
    result = [dict(zip(keys, row)) for row in values]
    return result

# Oczekiwany wynik
# >>> result
# [{'age': '30', 'firstname': 'Alice', 'lastname': 'Apricot'},
#  {'age': '31', 'firstname': 'Bob', 'lastname': 'Blackthorn'},
#  {'age': '32', 'firstname': 'Carol', 'lastname': 'Corn'},
#  {'age': '33', 'firstname': 'Dave', 'lastname': 'Durian'},
#  {'age': '34', 'firstname': 'Eve', 'lastname': 'Elderberry'},
#  {'age': '15', 'firstname': 'Mallory', 'lastname': 'Melon'}]

# Twoje rozwiązanie
def load(filename, /, *, fieldseparator=',', recordseparator=';'):
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)
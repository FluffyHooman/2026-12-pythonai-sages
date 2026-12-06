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

>>> assert all(type(x) is list for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `list`.'

>>> from pprint import pprint
>>> pprint(result, sort_dicts=False, width=79)
[['firstname', 'lastname', 'age'],
 ['Alice', 'Apricot', '30'],
 ['Bob', 'Blackthorn', '31'],
 ['Carol', 'Corn', '32'],
 ['Dave', 'Durian', '33'],
 ['Eve', 'Elderberry', '34'],
 ['Mallory', 'Melon', '15']]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = list[tuple[str,...]]
loads: Callable[[str,...], data]
result: data

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `loads()`, która deserializuje ze str do list[Sequence]:
#    - Argument: `string: str`
#    - Zwraca: `list[list[str]]`
# 2. Zdefiniuj `result: list[tuple]` z wynikiem funkcji `dumps()` dla `DATA`
# 3. Wymagania niefunkcjonalne:
#    - Nie używaj `import` ani żadnych modułów
#    - Nie konwertuj liczb do `int` lub `float`, pozostaw je jako `str`
#    - Quoting: żadne
#    - Field Separator: `,`
#    - Record Separator: `;`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `tuple()`
# - `str.split()`
# - `[x for x in data]`
# endregion

# Dane wejściowe
DATA = 'firstname,lastname,age;Alice,Apricot,30;Bob,Blackthorn,31;Carol,Corn,32;Dave,Durian,33;Eve,Elderberry,34;Mallory,Melon,15'

# Oczekiwany wynik
# >>> result
# [['firstname', 'lastname', 'age'],
#  ['Alice', 'Apricot', '30'],
#  ['Bob', 'Blackthorn', '31'],
#  ['Carol', 'Corn', '32'],
#  ['Dave', 'Durian', '33'],
#  ['Eve', 'Elderberry', '34'],
#  ['Mallory', 'Melon', '15']]

# Twoje rozwiązanie
def loads(string, /, *, fieldseparator=',', recordseparator=';'):
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)
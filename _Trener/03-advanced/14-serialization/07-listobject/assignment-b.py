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

>>> assert all(type(x) is User for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `User`.'

>>> from pprint import pprint
>>> pprint(result, sort_dicts=False, width=79)
[User(firstname='Alice', lastname='Apricot', age='30'),
 User(firstname='Bob', lastname='Blackthorn', age='31'),
 User(firstname='Carol', lastname='Corn', age='32'),
 User(firstname='Dave', lastname='Durian', age='33'),
 User(firstname='Eve', lastname='Elderberry', age='34'),
 User(firstname='Mallory', lastname='Melon', age='15')]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = list[object]
loads: Callable[[str,...], data]
result: data

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `loads()`, która deserializuje ze str do list[object]:
#    - Argument: `string: str`
#    - Zwraca: `list[object]`
# 2. Zdefiniuj `result: list[object]` z wynikiem funkcji `dumps()` dla `DATA`
# 3. Wymagania niefunkcjonalne:
#    - Nie używaj `import` ani żadnych modułów
#    - Nie konwertuj liczb do `int` lub `float`, pozostaw je jako `str`
#    - Quoting: żadne
#    - Field Separator: `,`
#    - Record Separator: `;`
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

class User:
    def __init__(self, firstname, lastname, age):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age

    def __repr__(self):
        clsname = self.__class__.__name__
        firstname = self.firstname
        lastname = self.lastname
        age = self.age
        return f'{clsname}({firstname=}, {lastname=}, {age=})'

# Oczekiwany wynik
# >>> result
# [User(firstname='Alice', lastname='Apricot', age='30'),
#  User(firstname='Bob', lastname='Blackthorn', age='31'),
#  User(firstname='Carol', lastname='Corn', age='32'),
#  User(firstname='Dave', lastname='Durian', age='33'),
#  User(firstname='Eve', lastname='Elderberry', age='34'),
#  User(firstname='Mallory', lastname='Melon', age='15')]

# Twoje rozwiązanie
def loads(string, /, *, fieldseparator=',', recordseparator=';'):
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> print(result)
"age","firstname","groups","lastname"
"30","Alice","[users, staff]","Apricot"
"31","Bob","[users, staff]","Blackthorn"
"32","Carol","[users]","Corn"
"33","Dave","[users]","Durian"
"34","Eve","[users, staff, admins]","Elderberry"
"15","Mallory","[]","Melon"
<BLANKLINE>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = list[User]
dumps: Callable[[data], str]
result: str

# endregion

# Treść zadania
# 1. Zmodyfikuj funkcję `dumps()`:
#    - Argument: `data: list[User]`
#    - Zwraca: `str`
#    - Funkcja konwertuje `data` do formatu CSV
#    - Dodaj cudzysłowie do wartości
#    - Pierwsza linia to nagłówek
# 2. Zdefiniuj `result: str` z
#    wynikiem funkcji `dumps()` dla `DATA`
# 3. Wymagania niefunkcjonalne:
#    - Nie używaj `import` ani żadnych modułów
#    - Quotechar: `"`
#    - Quoting: wszystkie
#    - Field Separator: `,`
#    - Lineseparator: `\n`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `str.join()`
# - `dict.keys()`
# - `dict.values()`
# - `[x for x in data]`
# endregion

# Dane wejściowe
class Group:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f'{self.name}'

class User:
    def __init__(self, firstname, lastname, age=None, groups=None):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age
        self.groups = groups if groups else []

    def __repr__(self):
        clsname = self.__class__.__qualname__
        arguments = ', '.join(f'{k}={v!r}' for k,v in vars(self).items())
        return f'{clsname}({arguments})'

DATA = [
    User(firstname='Alice', lastname='Apricot', age=30, groups=[
        Group('users'),
        Group('staff'),
    ]),

    User(firstname='Bob', lastname='Blackthorn', age=31, groups=[
        Group('users'),
        Group('staff'),
    ]),

    User(firstname='Carol', lastname='Corn', age=32, groups=[
        Group('users'),
    ]),

    User(firstname='Dave', lastname='Durian', age=33, groups=[
        Group('users'),
    ]),

    User(firstname='Eve', lastname='Elderberry', age=34, groups=[
        Group('users'),
        Group('staff'),
        Group('admins'),
    ]),

    User(firstname='Mallory', lastname='Melon', age=15, groups=[]),
]

# Oczekiwany wynik
# >>> result
# "age","firstname","groups","lastname"
# "30","Alice","[users, staff]","Apricot"
# "31","Bob","[users, staff]","Blackthorn"
# "32","Carol","[users]","Corn"
# "33","Dave","[users]","Durian"
# "34","Eve","[users, staff, admins]","Elderberry"
# "15","Mallory","[]","Melon"
# <BLANKLINE>

# Twoje rozwiązanie
def dumps(data):
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)
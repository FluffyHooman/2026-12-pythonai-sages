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

>>> assert type(result)

>>> from pprint import pprint
>>> pprint(result, width=90)
[User(firstname='Alice', lastname='Apricot', age=30),
 User(firstname='Bob', lastname='Blackthorn', age=31),
 User(firstname='Carol', lastname='Corn', age=32),
 User(firstname='Dave', lastname='Durian', age=33),
 User(firstname='Eve', lastname='Elderberry', age=34),
 User(firstname='Mallory', lastname='Melon', age=15)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
encoder: Callable[[object], dict]
result: str

# endregion

# Importy
import json

# Treść zadania
# 1. Zdeserializuj dane ze zmiennej `DATA`
# 2. Użyj modułu `json`
# 3. Zdefiniuj zmienną `result` z wynikiem
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict()`
# - `obj.__class__`
# - `cls.__name__`
# endregion

# Dane wejściowe
class User:
    def __init__(self, firstname, lastname, age=None):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age

    def __repr__(self):
        clsname = self.__class__.__name__
        firstname = self.firstname
        lastname = self.lastname
        age = self.age
        return f'{clsname}({firstname=}, {lastname=}, {age=})'

DATA = (
    '[{"firstname": "Alice", "lastname": "Apricot", "age": 30}, '
    '{"firstname": "Bob", "lastname": "Blackthorn", "age": 31}, '
    '{"firstname": "Carol", "lastname": "Corn", "age": 32}, '
    '{"firstname": "Dave", "lastname": "Durian", "age": 33}, '
    '{"firstname": "Eve", "lastname": "Elderberry", "age": 34}, '
    '{"firstname": "Mallory", "lastname": "Melon", "age": 15}]'
)

# Oczekiwany wynik
# >>> result
# [User(firstname='Alice', lastname='Apricot', age=30),
#  User(firstname='Bob', lastname='Blackthorn', age=31),
#  User(firstname='Carol', lastname='Corn', age=32),
#  User(firstname='Dave', lastname='Durian', age=33),
#  User(firstname='Eve', lastname='Elderberry', age=34),
#  User(firstname='Mallory', lastname='Melon', age=15)]

# Twoje rozwiązanie
def decoder():
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)
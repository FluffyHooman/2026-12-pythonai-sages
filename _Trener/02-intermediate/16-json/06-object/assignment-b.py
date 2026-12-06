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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> assert len(result) > 0, \
'Variable `result` has an invalid length; expected more than zero elements.'

>>> from pprint import pprint
>>> pprint(result, width=79)
('[{"_clsname": "User", "firstname": "Alice", "lastname": "Apricot", '
 '"groups": [{"_clsname": "Group", "name": "users"}, {"_clsname": "Group", '
 '"name": "staff"}]}, {"_clsname": "User", "firstname": "Bob", "lastname": '
 '"Blackthorn", "groups": [{"_clsname": "Group", "name": "users"}, '
 '{"_clsname": "Group", "name": "staff"}]}, {"_clsname": "User", "firstname": '
 '"Carol", "lastname": "Corn", "groups": [{"_clsname": "Group", "name": '
 '"users"}]}, {"_clsname": "User", "firstname": "Dave", "lastname": "Durian", '
 '"groups": [{"_clsname": "Group", "name": "users"}]}, {"_clsname": "User", '
 '"firstname": "Eve", "lastname": "Elderberry", "groups": [{"_clsname": '
 '"Group", "name": "users"}, {"_clsname": "Group", "name": "staff"}, '
 '{"_clsname": "Group", "name": "admins"}]}, {"_clsname": "User", '
 '"firstname": "Mallory", "lastname": "Melon", "groups": []}]')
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
# 1. Zserializuj dane `DATA` do JSON
# 2. Do każdego wiersza dodaj `_clsname` z nazwą klasy obiektu
# 3. Użyj modułu `json`
# 4. Zdefiniuj zmienną `result` z wynikiem
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict.pop()`
# - `globals()`
# - `cls(**obj)`
# endregion

# Dane wejściowe
class User:
    def __init__(self, firstname, lastname, groups=None):
        self.firstname = firstname
        self.lastname = lastname
        self.groups = groups if groups else []

    def __repr__(self):
        clsname = self.__class__.__name__
        firstname = self.firstname
        lastname = self.lastname
        groups = self.groups
        return f'{clsname}({firstname=}, {lastname=}, {groups=})'

class Group:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        clsname = self.__class__.__name__
        name = self.name
        return f'{clsname}({name=})'

DATA = [
    User(firstname='Alice', lastname='Apricot', groups=[
        Group('users'),
        Group('staff'),
    ]),

    User(firstname='Bob', lastname='Blackthorn', groups=[
        Group('users'),
        Group('staff'),
    ]),

    User(firstname='Carol', lastname='Corn', groups=[
        Group('users'),
    ]),

    User(firstname='Dave', lastname='Durian', groups=[
        Group('users'),
    ]),

    User(firstname='Eve', lastname='Elderberry', groups=[
        Group('users'),
        Group('staff'),
        Group('admins'),
    ]),

    User(firstname='Mallory', lastname='Melon', groups=[]),
]

# Oczekiwany wynik
# >>> result
# ('[{"_clsname": "User", "firstname": "Alice", "lastname": "Apricot", '
#  '"groups": [{"_clsname": "Group", "name": "users"}, {"_clsname": "Group", '
#  '"name": "staff"}]}, {"_clsname": "User", "firstname": "Bob", "lastname": '
#  '"Blackthorn", "groups": [{"_clsname": "Group", "name": "users"}, '
#  '{"_clsname": "Group", "name": "staff"}]}, {"_clsname": "User", "firstname": '
#  '"Carol", "lastname": "Corn", "groups": [{"_clsname": "Group", "name": '
#  '"users"}]}, {"_clsname": "User", "firstname": "Dave", "lastname": "Durian", '
#  '"groups": [{"_clsname": "Group", "name": "users"}]}, {"_clsname": "User", '
#  '"firstname": "Eve", "lastname": "Elderberry", "groups": [{"_clsname": '
#  '"Group", "name": "users"}, {"_clsname": "Group", "name": "staff"}, '
#  '{"_clsname": "Group", "name": "admins"}]}, {"_clsname": "User", '
#  '"firstname": "Mallory", "lastname": "Melon", "groups": []}]')

# Twoje rozwiązanie
def encoder():
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)
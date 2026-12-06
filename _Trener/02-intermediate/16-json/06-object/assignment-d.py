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

>>> type(result)
<class 'list'>

>>> len(result) > 0
True

>>> all(type(row) is User
...     for row in result)
True

>>> from pprint import pprint
>>> pprint(result)
[User(firstname='Alice', lastname='Apricot', groups=[Group(name='users'), Group(name='staff')]),
 User(firstname='Bob', lastname='Blackthorn', groups=[Group(name='users'), Group(name='staff')]),
 User(firstname='Carol', lastname='Corn', groups=[Group(name='users')]),
 User(firstname='Dave', lastname='Durian', groups=[Group(name='users')]),
 User(firstname='Eve', lastname='Elderberry', groups=[Group(name='users'), Group(name='staff'), Group(name='admins')]),
 User(firstname='Mallory', lastname='Melon', groups=[])]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
decoder: Callable[[dict], object]
result: list[object]

# endregion

# Importy
import json

# Treść zadania
# 1. Zdeserializuj dane ze zmiennej `DATA`
# 2. Użyj modułu `json`
# 3. Zdefiniuj zmienną `result` z wynikiem
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict.pop()`
# - `globals()`
# - `cls(**obj)`
# endregion

# Dane wejściowe
DATA = (
    '[{"_clsname": "User", "firstname": "Alice", "lastname": "Apricot", '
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
    '"firstname": "Mallory", "lastname": "Melon", "groups": []}]'
)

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

# Oczekiwany wynik
# >>> result
# [User(firstname='Alice', lastname='Apricot', groups=[Group(name='users'), Group(name='staff')]),
#  User(firstname='Bob', lastname='Blackthorn', groups=[Group(name='users'), Group(name='staff')]),
#  User(firstname='Carol', lastname='Corn', groups=[Group(name='users')]),
#  User(firstname='Dave', lastname='Durian', groups=[Group(name='users')]),
#  User(firstname='Eve', lastname='Elderberry', groups=[Group(name='users'), Group(name='staff'), Group(name='admins')]),
#  User(firstname='Mallory', lastname='Melon', groups=[])]

# Twoje rozwiązanie
def decoder():
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)
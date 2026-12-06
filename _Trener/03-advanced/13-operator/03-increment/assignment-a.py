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

>>> from pprint import pprint

>>> alice = User(firstname='Alice', lastname='Apricot', groups=[])
>>> alice += Group(1, 'users')
>>> alice += Group(2, 'staff')
>>> alice += Group(3, 'admins')

>>> pprint(alice, width=50)
User(firstname='Alice',
     lastname='Apricot',
     groups=[Group(gid=1, name='users'),
             Group(gid=2, name='staff'),
             Group(gid=3, name='admins')])
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Group: type
User: type

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Przeciąż operator `+=`
# 2. Spraw aby do obiektów klasy `User` można dodać `Group`, przykład:
#    - `alice = User(firstname='Alice', lastname='Apricot')`
#    - `alice += Group(1, 'users')`
#    - `alice += Group(2, 'staff')`
#    - `alice += Group(3, 'admins')`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `object.__iadd__() -> self`
# endregion

# Dane wejściowe
@dataclass
class Group:
    gid: int
    name: str

# Oczekiwany wynik
# >>> alice = User(firstname='Alice', lastname='Apricot', groups=[])
# >>> alice += Group(1, 'users')
# >>> alice += Group(2, 'staff')
# >>> alice += Group(3, 'admins')
#
# >>> pprint(alice, width=50)
# User(firstname='Alice',
#      lastname='Apricot',
#      groups=[Group(gid=1, name='users'),
#              Group(gid=2, name='staff'),
#              Group(gid=3, name='admins')])

# Twoje rozwiązanie
@dataclass
class User:
    firstname: str
    lastname: str
    groups: list[Group]

# Run Doctests
run_doctests(verbose=True)
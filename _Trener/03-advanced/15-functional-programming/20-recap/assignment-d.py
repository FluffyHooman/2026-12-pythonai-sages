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

>>> result = list(result)
>>> assert type(result) is list
>>> assert len(result) > 0
>>> assert all(type(x) is dict for x in result)

>>> pprint(result, width=200, sort_dicts=False)
[{'firstname': 'Alice', 'lastname': 'Apricot', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff'},
 {'firstname': 'Bob', 'lastname': 'Blackthorn', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff'},
 {'firstname': 'Carol', 'lastname': 'Corn', 'group1_gid': 1, 'group1_name': 'users'},
 {'firstname': 'Dave', 'lastname': 'Durian', 'group1_gid': 1, 'group1_name': 'users'},
 {'firstname': 'Eve', 'lastname': 'Elderberry', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff', 'group3_gid': 3, 'group3_name': 'admins'},
 {'firstname': 'Mallory', 'lastname': 'Melon'}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: map

# endregion

# Importy
from itertools import starmap
from functools import reduce
from operator import or_

# Treść zadania
# 0. Zwróć uwagę, że zadanie jest bardzo podobne do poprzedniego,
#    różni się tylko tym, że dane są reprezentowane przez klasy, a nie słowniki
# 1. Zmodyfikuj podane rozwiązanie (działające na słownikach) tak, aby działało na klasach
# 2. Przekonwertuj `DATA` do formatu z jedną kolumną dla każdego atrybutu, np:
#    - `Group1_year`, `Group2_year`,
#    - `Group1_name`, `Group2_name`
# 3. Zwróć uwagę, że enumeracja zaczyna się od jeden
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `vars(obj)` -> `dict`
# endregion

# Dane wejściowe
class User:
    def __init__(self, firstname, lastname, groups=()):
        self.firstname = firstname
        self.lastname = lastname
        self.groups = list(groups)

class Group:
    def __init__(self, gid, name):
        self.gid = gid
        self.name = name

DATA = [
    User(firstname='Alice', lastname='Apricot', groups=[
        Group(gid=1, name='users'),
        Group(gid=2, name='staff'),
    ]),

    User(firstname='Bob', lastname='Blackthorn', groups=[
        Group(gid=1, name='users'),
        Group(gid=2, name='staff'),
    ]),

    User(firstname='Carol', lastname='Corn', groups=[
        Group(gid=1, name='users'),
    ]),

    User(firstname='Dave', lastname='Durian', groups=[
        Group(gid=1, name='users'),
    ]),

    User(firstname='Eve', lastname='Elderberry', groups=[
        Group(gid=1, name='users'),
        Group(gid=2, name='staff'),
        Group(gid=3, name='admins'),
    ]),

    User(firstname='Mallory', lastname='Melon', groups=[]),
]

# Oczekiwany wynik
# >>> result
# [{'firstname': 'Alice', 'lastname': 'Apricot', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff'},
#  {'firstname': 'Bob', 'lastname': 'Blackthorn', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff'},
#  {'firstname': 'Carol', 'lastname': 'Corn', 'group1_gid': 1, 'group1_name': 'users'},
#  {'firstname': 'Dave', 'lastname': 'Durian', 'group1_gid': 1, 'group1_name': 'users'},
#  {'firstname': 'Eve', 'lastname': 'Elderberry', 'group1_gid': 1, 'group1_name': 'users', 'group2_gid': 2, 'group2_name': 'staff', 'group3_gid': 3, 'group3_name': 'admins'},
#  {'firstname': 'Mallory', 'lastname': 'Melon'}]

# Twoje rozwiązanie
def flat(i, groupobj):
    group = groupobj
    gid = group.get('gid')
    name = group.get('name')
    return {f'group{i}_gid': gid, f'group{i}_name': name}

def flatten(groups):
    dicts = starmap(flat, enumerate(groups, start=1))
    return reduce(or_, dicts, {})

def convert(userobj):
    user = userobj
    firstname = user.get('firstname')
    lastname = user.get('lastname')
    groups = flatten(user.get('groups'))
    return {'firstname': firstname, 'lastname': lastname} | groups

result = map(convert, DATA)

# Run Doctests
run_doctests(verbose=True)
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

>>> assert type(result) in (list, tuple, starmap), \
'Variable `result` has an invalid type; expected: `list`, `tuple` or `starmap`.'

>>> result = list(result)

>>> assert all(type(x) is User for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `User`.'

>>> from os import remove
>>> remove(FILE)

>>> from pprint import pprint
>>> pprint(result, sort_dicts=False)
[User(firstname='Alice', lastname='Apricot', age='30'),
 User(firstname='Bob', lastname='Blackthorn', age='31'),
 User(firstname='Carol', lastname='Corn', age='32'),
 User(firstname='Dave', lastname='Durian', age='33'),
 User(firstname='Eve', lastname='Elderberry', age='34'),
 User(firstname='Mallory', lastname='Melon', age='15')]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[User] | tuple[User] | starmap[User]

# endregion

# Importy
import csv
from itertools import starmap

# Treść zadania
# 1. Wczytaj dane z pliku `FILE` w formacie CSV
# 2. Zdefiniuj `result` z wynikiem
# 3. Użyj wbudowanego modułu `csv`
# 4. Zauważ, że chcemy list[User] a nie list[dict]
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
FILE = r'_temporary.csv'

DATA = """firstname,lastname,age
Alice,Apricot,30
Bob,Blackthorn,31
Carol,Corn,32
Dave,Durian,33
Eve,Elderberry,34
Mallory,Melon,15
"""

with open(FILE, mode='wt', newline='\n') as file:
    file.write(DATA.lstrip())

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
with open(FILE, mode='rt', newline='\n') as file:
    result = ...

# Run Doctests
run_doctests(verbose=True)
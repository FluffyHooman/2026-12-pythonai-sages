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

>>> assert type(result) is map, \
'Variable `result` has an invalid type; expected: `map`.'

>>> result = tuple(result)

>>> assert all(type(x) is str for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `str`.'

>>> from pprint import pprint
>>> pprint(result, width=30, sort_dicts=False)
('User alice logged-in',
 'User bob logged-in',
 'User carol logged-in',
 'User dave logged-in',
 'User eve logged-in')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: map

# endregion

# Treść zadania
# 1. Zdefiniuj `result: map` z zalogowanymi użytkownikami z `DATA`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `map()`
# - `class.method(instance)`
# endregion

# Dane wejściowe
class User:
    def __init__(self, username, uid):
        self.username = username
        self.uid = uid

    def login(self):
        return f'User {self.username} logged-in'

USERS = [
    User('alice', uid=1000),
    User('bob', uid=1001),
    User('carol', uid=1002),
    User('dave', uid=1003),
    User('eve', uid=1004),
]

# Oczekiwany wynik
# >>> result
# ('User alice logged-in',
#  'User bob logged-in',
#  'User carol logged-in',
#  'User dave logged-in',
#  'User eve logged-in')

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
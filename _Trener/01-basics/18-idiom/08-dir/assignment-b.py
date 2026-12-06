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
>>> from inspect import isclass

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> assert 'authenticated' in result
>>> assert 'password' in result
>>> assert 'username' in result
>>> assert '__init__' in result
>>> assert 'login' in result
>>> assert 'logout' in result

>>> result  # doctest: +NORMALIZE_WHITESPACE
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__',
 '__eq__', '__firstlineno__', '__format__', '__ge__', '__getattribute__',
 '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__',
 '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__',
 '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__',
 '__static_attributes__', '__str__', '__subclasshook__', '__weakref__',
 'authenticated', 'login', 'logout', 'password', 'username']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, str|bool]

# endregion

# Treść zadania
# 1. Pobierz listę atrybutów instancji `alice`
# 2. Zdefiniuj `result: list` z wynikiem
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.authenticated = False

    def login(self):
        self.authenticated = True

    def logout(self):
        self.authenticated = False

alice = User('alice', 'secret')

# Oczekiwany wynik
# >>> result
# ['__class__', '__delattr__', '__dict__', '__dir__', '__doc__',
#  '__eq__', '__firstlineno__', '__format__', '__ge__', '__getattribute__',
#  '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__',
#  '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__',
#  '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__',
#  '__static_attributes__', '__str__', '__subclasshook__', '__weakref__',
#  'authenticated', 'login', 'logout', 'password', 'username']

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
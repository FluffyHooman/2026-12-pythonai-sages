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

>>> assert isinstance(alice, User)

>>> assert hasattr(alice, 'firstname'), \
'Object `alice` has an invalid attribute; expected: to have an attribute `firstname`.'

>>> assert hasattr(alice, 'lastname'), \
'Object `alice` has an invalid attribute; expected: to have an attribute `lastname`.'

>>> assert hasattr(alice, 'authenticated'), \
'Object `alice` has an invalid attribute; expected: to have an attribute `authenticated`.'

>>> assert getattr(alice, 'firstname') == 'Alice'
>>> assert getattr(alice, 'lastname') == 'Apricot'
>>> assert getattr(alice, 'authenticated') is False

>>> assert type(result) is dict
>>> assert len(result) == 3

>>> assert 'firstname' in result
>>> assert 'lastname' in result
>>> assert 'authenticated' in result

>>> result
{'firstname': 'Alice', 'lastname': 'Apricot', 'authenticated': False}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, str|bool]

# endregion

# Treść zadania
# 1. Pobierz stan obiektu `alice` (wszystkie atrybuty i wartości w formacie dict)
# 2. Zdefiniuj `result: dict` z wynikiem
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class User:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.authenticated = False

    def login(self, username, password):
        self.authenticated = True

    def logout(self):
        self.authenticated = False

alice = User('Alice', 'Apricot')

# Oczekiwany wynik
# >>> result
# {'firstname': 'Alice', 'lastname': 'Apricot', 'authenticated': False}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
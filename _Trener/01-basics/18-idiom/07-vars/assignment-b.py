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

>>> assert '__init__' in result
>>> assert 'login' in result
>>> assert 'logout' in result

>>> pprint(result, width=120)  # doctest: +ELLIPSIS
mappingproxy({'__dict__': <attribute '__dict__'>,
              '__doc__': None,
              '__firstlineno__': ...,
              '__init__': <function User.__init__ at 0x...>,
              '__module__': ...,
              '__static_attributes__': ('authenticated', 'password', 'username'),
              '__weakref__': <attribute '__weakref__'>,
              'login': <function User.login at 0x...>,
              'logout': <function User.logout at 0x...>})
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, str|bool]

# endregion

# Treść zadania
# 1. Pobierz stan klasy `User` (wszystkie atrybuty i wartości w formacie dict)
# 2. Zdefiniuj `result: dict` z wynikiem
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

# Oczekiwany wynik
# >>> result
# mappingproxy({'__dict__': <attribute '__dict__' of 'User' objects>,
#               '__doc__': None,
#               '__firstlineno__': ...,
#               '__init__': <function User.__init__ at 0x...>,
#               '__module__': '...',
#               '__static_attributes__': ('authenticated', 'password', 'username'),
#               '__weakref__': <attribute '__weakref__' of 'User' objects>,
#               'login': <function User.login at 0x...>,
#               'logout': <function User.logout at 0x...>})

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
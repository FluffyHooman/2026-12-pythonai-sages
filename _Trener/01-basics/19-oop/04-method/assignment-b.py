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

>>> from inspect import isclass, ismethod

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> alice = User()
>>> assert ismethod(alice.login)
>>> assert ismethod(alice.logout)

>>> alice.login()
User logged-in

>>> alice.logout()
User logged-out
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
login: Callable[[object], None]
logout: Callable[[object], None]

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `User`
# 2. Dodaj nową metodę `logout` w klasie `User`
# 3. Metoda wypisuje 'User logged-out'
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> alice = User()
#
# >>> alice.login()
# User logged-in
#
# >>> alice.logout()
# User logged-out

# Twoje rozwiązanie
class User:
    def login(self):
        print('User logged-in')

# Run Doctests
run_doctests(verbose=True)
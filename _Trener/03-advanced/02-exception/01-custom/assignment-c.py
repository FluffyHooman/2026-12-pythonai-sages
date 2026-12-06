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

>>> from inspect import isclass

>>> isclass(User.DoesNotExist)
True
>>> issubclass(User.DoesNotExist, Exception)
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
User: type
DoesNotExist: type[Exception]

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `User`
# 2. Dodaj nowy wyjątek `DoesNotExist` wewnątrz klasy `User`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `class`
# - `pass`
# endregion

# Oczekiwany wynik
# >>> raise User.DoesNotExist()
# Traceback (most recent call last):
# User.DoesNotExist

# Twoje rozwiązanie
class User:
    def __init__(self, username):
        self.username = username

    def __str__(self):
        return f"User('{self.username}')"

# Run Doctests
run_doctests(verbose=True)
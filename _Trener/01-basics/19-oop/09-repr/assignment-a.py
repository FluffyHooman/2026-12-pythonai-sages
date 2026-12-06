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

>>> assert hasattr(User, '__init__'), \
'Class `User` has an invalid attribute; expected: to have an attribute `__init__`.'

>>> assert hasattr(User, '__repr__'), \
'Class `User` has an invalid attribute; expected: to have an attribute `__repr__`.'

>>> alice = User('Alice', 'Apricot')
>>> result = repr(alice)
>>> pprint(result)
"User(firstname='Alice', lastname='Apricot')"
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
__repr__: Callable[[object], str]

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `User`
# 2. Zdefiniuj nową metodę `__repr__` do wyświetlania nazwy klasy, pól i ich wartości
#    przykład: "User(firstname='Alice', lastname='Apricot')"
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> alice = User('Alice', 'Apricot')
# >>> repr(alice)
# "User(firstname='Alice', lastname='Apricot')"

# Twoje rozwiązanie
class User:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname

# Run Doctests
run_doctests(verbose=True)
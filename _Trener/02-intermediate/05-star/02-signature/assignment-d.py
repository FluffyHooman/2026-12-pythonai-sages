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
>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> result = User('Alice', 'Apricot', age=30)
>>> assert isinstance(result, User)

>>> User('Alice', 'Apricot', 30)
Traceback (most recent call last):
TypeError: User.__init__() takes 3 positional arguments but 4 were given

>>> User('Alice', lastname='Apricot', age=30)
Traceback (most recent call last):
TypeError: User.__init__() got some positional-only arguments passed as keyword arguments: 'lastname'

>>> User(firstname='Alice', lastname='Apricot', age=30)
Traceback (most recent call last):
TypeError: User.__init__() got some positional-only arguments passed as keyword arguments: 'firstname, lastname'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
__init__: Callable[[str,str,str], None]

# endregion

# Treść zadania
# 1. Użyj klasę `User`
# 2. Zrefaktoruj metodę `__init__()` aby wymagała podawanie argumentów:
#    - Tylko pozycyjne: `firstname` i `lastname`
#    - Tylko nazwanie (keyword): `age`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> User('Alice', 'Apricot', age=30)
#
# >>> User('Alice', 'Apricot', 30)
# Traceback (most recent call last):
# TypeError: User.__init__() takes 3 positional arguments but 4 were given
#
# >>> User('Alice', lastname='Apricot', age=30)
# Traceback (most recent call last):
# TypeError: User.__init__() got some positional-only arguments passed as keyword arguments: 'lastname'
#
# >>> User(firstname='Alice', lastname='Apricot', age=30)
# Traceback (most recent call last):
# TypeError: User.__init__() got some positional-only arguments passed as keyword arguments: 'firstname, lastname'

# Twoje rozwiązanie
class User:
    def __init__(self, firstname, lastname, age):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age

# Run Doctests
run_doctests(verbose=True)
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

>>> assert type(result) is User, \
'Variable `result` has an invalid type; expected: `User`.'

>>> result  # doctest: +NORMALIZE_WHITESPACE
User(firstname='Alice', lastname='Apricot', age=30)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: 'User'

# endregion

# Treść zadania
# 1. Użyj wyrażenia z gwiazdką do stworzenia `User` z `DATA`
# 2. Zdefiniuj zmienną `result` z obiektem `User`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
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

DATA = {
    'firstname': 'Alice',
    'lastname': 'Apricot',
    'age': 30,
}

# Oczekiwany wynik
# >>> result
# User(firstname='Alice', lastname='Apricot', age=30)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
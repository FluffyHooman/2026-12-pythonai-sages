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

>>> assert sys.version_info >= (3, 14), \
'Python has an is invalid version; expected: `3.14` or newer.'

>>> from inspect import isclass

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> result = User('Alice', 'Apricot', friend=User('Bob', 'Blackthorn'))
>>>
>>> assert type(result) is User, \
'Result has an invalid type; expected: `User`.'

>>> assert hasattr(result, 'friend'), \
'Result has an invalid attribute; expected: to have an attribute `friend`.'

>>> assert type(result.friend) is User, \
'Result has an invalid attribute; expected: `friend` to be of type `User`.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
User: type

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zmodyfikuj dataclass `User`, aby miał opcjonalny atrybut `friend` (domyślnie `None`)
# 2. Użyj odwołania w przód
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
@dataclass
class Group:
    gid: int
    name: str

# Oczekiwany wynik
# @dataclass
# class User:
#     firstname: str
#     lastname: str
#     friend: ...

# Twoje rozwiązanie
@dataclass
class User:
    firstname: str
    lastname: str

# Run Doctests
run_doctests(verbose=True)
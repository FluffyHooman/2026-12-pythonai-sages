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

>>> assert hasattr(User, '__annotations__'), \
'Class `User` has an invalid attribute; expected: to have an attribute `__annotations__`.'

>>> alice = User('Alice', 'Apricot')
>>> assert '_User__firstname' in vars(alice)
>>> assert '_User__lastname' in vars(alice)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
__init__: Callable[[str, str], None]

# endregion

# Treść zadania
# 1. Stwórz klasę `User`, z atrybutami:
#    - `firstname: str` (private)
#    - `lastname: str` (private)
# 2. Atrybuty mają być ustawiane przy inicjalizacji z parametrów konstruktora
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> alice = User('Alice', 'Apricot')
# >>> vars(alice)
# {'_User__firstname': 'Alice', '_User__lastname': 'Apricot'}

# Twoje rozwiązanie
class User:
    def __init__(self):
        ...

# Run Doctests
run_doctests(verbose=True)
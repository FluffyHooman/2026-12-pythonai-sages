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

>>> alice = User('mwatney', 'Ares3')
>>> bob = User('mlewis', 'Nasa1')
>>> assert 'firstname' in vars(alice)
>>> assert 'lastname' in vars(alice)
>>> assert 'groups' in vars(alice)
>>> assert 'firstname' in vars(bob)
>>> assert 'lastname' in vars(bob)
>>> assert 'groups' in vars(bob)
>>> assert alice.groups is not bob.groups
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
__init__: Callable[[str, str, list[str]], None]

# endregion

# Treść zadania
# 1. Stwórz klasę `User`, z atrybutami:
#    - `firstname: str` (wymagane)
#    - `lastname: str` (wymagane)
#    - `groups: list[str]` (opcjonalne)
# 2. Atrybuty mają być ustawiane przy inicjalizacji z parametrów konstruktora
# 3. Uniknij problemu mutowalnych parametrów
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> alice = User('Alice', 'Apricot')
# >>> bob = User('Bob', 'Blackthorn')
#
# >>> alice.groups.append('users')
# >>> alice.groups.append('staff')
# >>> alice.groups.append('admins')
#
# >>> alice.groups
# ['users', 'staff', 'admins']
#
# >>> bob.groups
# []

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
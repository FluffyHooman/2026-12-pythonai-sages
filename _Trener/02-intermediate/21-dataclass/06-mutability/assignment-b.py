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
'Object `User` has an invalid attribute; expected: to have an attribute `__annotations__`.'

>>> assert 'firstname' in User.__dataclass_fields__
>>> assert 'lastname' in User.__dataclass_fields__
>>> assert 'groups' in User.__dataclass_fields__

>>> alice = User('alice', 'secret')
>>> assert alice.firstname == 'alice'

>>> assert alice.lastname == 'secret'

>>> assert alice.groups == ['user', 'staff']

>>> bob = User('bob', 'qwerty')
>>> assert bob.firstname == 'bob'

>>> assert bob.lastname == 'qwerty'

>>> assert bob.groups == ['user', 'staff']

>>> assert id(alice.groups) != id(bob.groups)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
User: type
firstname: str
lastname: str
groups: list[str]

# endregion

# Importy
from dataclasses import dataclass, field

# Treść zadania
# 1. Stwórz dataklasę `User`, z atrybutami:
#    - `firstname: str` (wymagane)
#    - `lastname: str` (wymagane)
#    - `groups: list[str]` (opcjonalne), domyślnie: ['user', 'staff']
# 2. Atrybuty mają być ustawiane przy inicjalizacji z parametrów konstruktora
# 3. Uniknij problemu mutowalnych parametrów
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `field(default_factory=lambda: [...])`
# endregion

# Twoje rozwiązanie
@dataclass
class User:
    ...

# Run Doctests
run_doctests(verbose=True)
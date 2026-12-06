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

>>> alice = User('Alice', 'Apricot')
>>> assert hasattr(alice, 'firstname'), \
'Object `alice` has an invalid attribute; expected: to have an attribute `firstname`.'

>>> assert hasattr(alice, 'lastname'), \
'Object `alice` has an invalid attribute; expected: to have an attribute `lastname`.'

>>> assert hasattr(alice, 'groups'), \
'Object `alice` has an invalid attribute; expected: to have an attribute `groups`.'

>>> assert hasattr(alice, '__iter__'), \
'Object `alice` has an invalid attribute; expected: to have an attribute `__iter__`.'

>>> assert hasattr(alice, '__next__'), \
'Object `alice` has an invalid attribute; expected: to have an attribute `__next__`.'

>>> assert ismethod(alice.__iter__)
>>> assert ismethod(alice.__next__)

>>> alice = User('Alice', 'Apricot', groups=(
...     Group(gid=1, name='users'),
...     Group(gid=2, name='staff'),
...     Group(gid=3, name='admins'),
... ))

>>> for group in alice:
...     print(group)
Group(gid=1, name='users')
Group(gid=2, name='staff')
Group(gid=3, name='admins')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
__iter__: Callable[[object], object]
__next__: Callable[[object], object]

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zmodyfikuj klasy aby zaimplementować protokół iterator
# 2. Iterator powinien zwracać instancje `Group`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
@dataclass
class Group:
    gid: int
    name: str

# Oczekiwany wynik
# >>> alice = User('Alice', 'Apricot', groups=(
# ...     Group(gid=1, name='users'),
# ...     Group(gid=2, name='staff'),
# ...     Group(gid=3, name='admins'),
# ... ))
#
# >>> for group in alice:
# ...     print(group)
# Group(gid=1, name='users')
# Group(gid=2, name='staff')

# Twoje rozwiązanie
@dataclass
class User:
    firstname: str
    lastname: str
    groups: tuple = ()

# Run Doctests
run_doctests(verbose=True)
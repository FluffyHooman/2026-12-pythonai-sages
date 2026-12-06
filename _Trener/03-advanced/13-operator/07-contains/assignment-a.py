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

>>> root = Group(gid=0, name='root')
>>> users = Group(gid=1, name='users')
>>> staff = Group(gid=2, name='staff')
>>> admins = Group(gid=3, name='admins')
>>>
>>> alice = User(firstname='Alice', lastname='Apricot', groups=[
...     Group(gid=1, name='users'),
...     Group(gid=2, name='staff'),
...     Group(gid=3, name='admins'),
... ])

>>> root in alice
False

>>> users in alice
True

>>> Group(gid=1, name='users') == Group(gid=1, name='users')
True
>>> Group(gid=1, name='users') == Group(gid=2, name='staff')
False
>>> Group(gid=1, name='users') == Group(gid=3, name='admins')
False
>>> Group(gid=1, name='users') == Group(gid=0, name='root')
False

>>> Group(gid=0, name='root') in alice
False
>>> Group(gid=1, name='users') in alice
True
>>> Group(gid=2, name='staff') in alice
True
>>> Group(gid=3, name='admins') in alice
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Group: type
User: type
__eq__: Callable[[object, object], bool]

# endregion

# Treść zadania
# 1. Nadpisz operator `in` aby sprawdzał, czy użytkownik należy do grupy
#    przykład: `Group(gid=1, name='users') in alice` powinno zwrócić `True`
# 2. Nie używaj `dataclasses`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `object.__contains__()`
# - `object.__eq__()`
# endregion

# Oczekiwany wynik
# >>> alice = User(firstname='Alice', lastname='Apricot', groups=[
# ...     Group(gid=1, name='users'),
# ...     Group(gid=2, name='staff'),
# ...     Group(gid=3, name='admins'),
# ... ])
#
# >>> Group(gid=0, name='root') in alice
# False
#
# >>> Group(gid=1, name='users') in alice
# True

# Twoje rozwiązanie
class Group:
    gid: int
    name: str

    def __init__(self, gid: int, name: str) -> None:
        self.gid = gid
        self.name = name

class User:
    firstname: str
    lastname: str
    groups: list[Group]

    def __init__(self, firstname: str, lastname: str, groups: list) -> None:
        self.firstname = firstname
        self.lastname = lastname
        self.groups = groups

# Run Doctests
run_doctests(verbose=True)
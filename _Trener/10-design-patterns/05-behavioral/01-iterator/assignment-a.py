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

>>> users = Group()
>>> users += 'Alice'
>>> users += 'Bob'
>>> users += 'Carol'
>>>
>>> for member in users:
...     print(member)
Alice
Bob
Carol
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Group: type
__iadd__: Callable[[object, str], object]
__iter__: Callable[[object], object]
__next__: Callable[[object], str]

# endregion

# Treść zadania
# 1. Zaimplementuj wzorzec Iterator aby umożliwić iterowanie po członkach `Group` za pomocą pętli `for`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> users = Group()
# >>>
# >>> users += 'Alice'
# >>> users += 'Bob'
# >>> users += 'Carol'
# >>>
# >>> for member in users:
# ...     print(member)
# Alice
# Bob
# Carol

# Twoje rozwiązanie
class Group:
    def __init__(self):
        self.members = list()

    def __iadd__(self, other):
        self.members.append(other)
        return self

# Run Doctests
run_doctests(verbose=True)
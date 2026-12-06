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

>>> a = Borg()
>>> b = Borg()

>>> a is b
False

>>> a.name = 'Mark'
>>> b.name
'Mark'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Borg: type

# endregion

# Treść zadania
# 1. Zaimplementuj wzorzec Borg
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class Borg:
    ...

# Run Doctests
run_doctests(verbose=True)
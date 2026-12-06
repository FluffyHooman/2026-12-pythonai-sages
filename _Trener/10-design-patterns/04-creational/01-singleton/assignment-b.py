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

>>> result1 = Database.connect()
>>> result2 = Database.connect()

>>> assert type(result1) is Database, \
'Variable `result1` has an invalid type; expected: `Database`.'

>>> assert type(result2) is Database, \
'Variable `result1` has an invalid type; expected: `Database`.'

>>> result1 is result2
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Self

# endregion

# Treść zadania
# 1. Stwórz klasę singleton `Database`
# 2. Użyj metody klasy `connect()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class Database:
    ...

# Run Doctests
run_doctests(verbose=True)
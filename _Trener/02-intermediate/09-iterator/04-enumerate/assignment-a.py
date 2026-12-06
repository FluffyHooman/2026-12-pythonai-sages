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

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert all(type(x) is int for x in result.keys()), \
'Variable `result.keys()` has elements of an invalid type; all items should be: `int`.'

>>> assert all(type(x) is str for x in result.values()), \
'Variable `result.values()` has elements of an invalid type; all items should be: `str`.'

>>> result
{0: 'users', 1: 'staff', 2: 'admins'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[int,str]

# endregion

# Treść zadania
# 1. Zdefiniuj `result: dict`
# 2. Przypisz do `result` przekonwertowane `DATA` do `dict`
# 3. Użyj `enumerate()` i `dict()`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict()`
# - `enumerate()`
# endregion

# Dane wejściowe
DATA = ['users', 'staff', 'admins']

# Oczekiwany wynik
# result
# {0: 'users', 1: 'staff', 2: 'admins'}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
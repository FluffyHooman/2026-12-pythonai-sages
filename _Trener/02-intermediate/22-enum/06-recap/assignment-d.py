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

>>> assert Flag in Permission.mro(), \
'Permission must be an Flag'

>>> assert len(Permission) == 3, \
'Variable `Permission` has an invalid length; expected: `3`.'

>>> assert hasattr(Permission, 'READ'), \
'Object `Permission` has an invalid attribute; expected: to have an attribute `READ`.'

>>> assert hasattr(Permission, 'WRITE'), \
'Object `Permission` has an invalid attribute; expected: to have an attribute `WRITE`.'

>>> assert hasattr(Permission, 'EXECUTE'), \
'Object `Permission` has an invalid attribute; expected: to have an attribute `EXECUTE`.'

>>> assert Permission.READ.value == 0b100
>>> assert Permission.WRITE.value == 0b010
>>> assert Permission.EXECUTE.value == 0b001
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Permission: type[Flag]

# endregion

# Importy
from enum import Flag

# Treść zadania
# 1. Zdefiniuj enum `Permission`:
# - nazwa: READ, wartość: 0b100
# - nazwa: WRITE, wartość: 0b010
# - nazwa: EXECUTE, wartość: 0b001
# 2. Użyj `Flag`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> Permission.READ.value
# 0b100
#
# >>> Permission.WRITE.value
# 0b010
#
# >>> Permission.EXECUTE.value
# 0b001

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
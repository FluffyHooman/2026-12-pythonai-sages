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

>>> assert StrEnum in Color.mro(), \
'Color must be an StrEnum'

>>> assert len(Color) == 3, \
'Variable `Color` has an invalid length; expected: `3`.'

>>> assert hasattr(Color, 'RED'), \
'Object `Color` has an invalid attribute; expected: to have an attribute `RED`.'

>>> assert hasattr(Color, 'GREEN'), \
'Object `Color` has an invalid attribute; expected: to have an attribute `GREEN`.'

>>> assert hasattr(Color, 'BLUE'), \
'Object `Color` has an invalid attribute; expected: to have an attribute `BLUE`.'

>>> assert Color.RED.value == 'red'

>>> assert Color.GREEN.value == 'green'

>>> assert Color.BLUE.value == 'blue'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Color: type[StrEnum]

# endregion

# Importy
from enum import StrEnum

# Treść zadania
# 1. Zdefiniuj enum `Color`:
# - nazwa: RED, wartość: 'red'
# - nazwa: GREEN, wartość: 'green'
# - nazwa: BLUE, wartość: 'blue'
# 2. Użyj `StrEnum`
# 3. Nie używaj `auto()`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> Color.RED.value
# 'red'
#
# >>> Color.GREEN.value
# 'green'
#
# >>> Color.BLUE.value
# 'blue'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
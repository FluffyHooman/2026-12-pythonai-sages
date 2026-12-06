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

>>> assert Enum in Language.mro(), \
'Class `Language` has an invalid type; expected: `Enum`.'

>>> assert len(Language) == 3, \
'Variable `Language` has an invalid length; expected: `3`.'

>>> assert hasattr(Language, 'PL'), \
'Object `Language` has an invalid attribute; expected: to have an attribute `PL`.'

>>> assert hasattr(Language, 'EN'), \
'Object `Language` has an invalid attribute; expected: to have an attribute `EN`.'

>>> assert hasattr(Language, 'DE'), \
'Object `Language` has an invalid attribute; expected: to have an attribute `DE`.'

>>> assert Language.PL.value == 'polish'

>>> assert Language.EN.value == 'english'

>>> assert Language.DE.value == 'german'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Language: type[Enum]

# endregion

# Importy
from enum import Enum

# Treść zadania
# 1. Zdefiniuj enum `Language`:
# - nazwa: PL, wartość: 'polish'
# - nazwa: EN, wartość: 'english'
# - nazwa: DE, wartość: 'german'
# 2. Użyj `Enum`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> Language.PL.value
# 'polish'
#
# >>> Language.EN.value
# 'english'
#
# >>> Language.DE.value
# 'german'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
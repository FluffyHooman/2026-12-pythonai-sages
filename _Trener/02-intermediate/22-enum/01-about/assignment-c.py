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

>>> assert Enum in Color.mro(), \
'Class `Color` has an invalid type; expected: `Enum`.'

>>> assert len(Color) == 3, \
'Variable `Color` has an invalid length; expected: `3`.'

>>> assert hasattr(Color, 'RED'), \
'Object `Color` has an invalid attribute; expected: to have an attribute `RED`.'

>>> assert hasattr(Color, 'GREEN'), \
'Object `Color` has an invalid attribute; expected: to have an attribute `GREEN`.'

>>> assert hasattr(Color, 'BLUE'), \
'Object `Color` has an invalid attribute; expected: to have an attribute `BLUE`.'

>>> assert Color.RED.value == '#FF0000'
>>> assert Color.GREEN.value == '#00FF00'
>>> assert Color.BLUE.value == '#0000FF'

>>> assert isinstance(result, bool), \
'Variable `result` has invalid type, must be a bool'

>>> result
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: bool

# endregion

# Importy
from enum import Enum

# Treść zadania
# 1. Sprawdź czy `DATA` jest `Color.RED`
# 2. Zdefiniuj zmienną `result` z wynikiem
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class Color(Enum):
    RED = '#FF0000'
    GREEN = '#00FF00'
    BLUE = '#0000FF'

DATA = Color('#FF0000')

# Oczekiwany wynik
# >>> result
# True

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
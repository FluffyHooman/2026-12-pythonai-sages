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

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is str, \
'Variable `result1` has an invalid type; expected: `str`.'

>>> result1
'RED'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is str, \
'Variable `result2` has an invalid type; expected: `str`.'

>>> result2
'#FF0000'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: str
result2: str

# endregion

# Importy
from enum import Enum

# Treść zadania
# 1. Zdefiniuj zmienną `result1` z nazwą koloru w `DATA`
# 2. Zdefiniuj zmienną `result2` z wartością koloru w `DATA`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class Color(Enum):
    RED = '#FF0000'
    GREEN = '#00FF00'
    BLUE = '#0000FF'

DATA = Color('#FF0000')

# Oczekiwany wynik
# >>> result1
# 'RED'
#
# >>> result2
# '#FF0000'

# Twoje rozwiązanie
result1 = ...
result2 = ...

# Run Doctests
run_doctests(verbose=True)
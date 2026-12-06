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

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is int, \
'Variable `result1` has an invalid type; expected: `int`.'
>>> result1
1969

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is int, \
'Variable `result2` has an invalid type; expected: `int`.'
>>> result2
7

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is int, \
'Variable `result3` has an invalid type; expected: `int`.'
>>> result3
21
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: int
result2: int
result3: int

# endregion

# Importy
from datetime import date

# Treść zadania
# 1. Użyj `DATA: date`
# 2. Zdefiniuj zmienne:
#    - `result1: int` z rokiem z `DATA`
#    - `result2: int` z miesiącem z `DATA`
#    - `result3: int` z dniem z `DATA`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = date(1969, 7, 21)

# Oczekiwany wynik
# >>> result1
# 1969
#
# >>> result2
# 7
#
# >>> result3
# 21

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...

# Run Doctests
run_doctests(verbose=True)
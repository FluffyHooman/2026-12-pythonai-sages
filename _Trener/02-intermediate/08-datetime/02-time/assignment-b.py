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
2

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is int, \
'Variable `result2` has an invalid type; expected: `int`.'
>>> result2
56

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is int, \
'Variable `result3` has an invalid type; expected: `int`.'
>>> result3
15

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert type(result4) is int, \
'Variable `result4` has an invalid type; expected: `int`.'
>>> result4
0
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: int
result2: int
result3: int
result4: int

# endregion

# Importy
from datetime import time

# Treść zadania
# 1. Użyj `DATA: time`
# 2. Zdefiniuj zmienne:
#    - `result1: int` z godziną z `DATA`
#    - `result2: int` z minutą z `DATA`
#    - `result3: int` z sekundą z `DATA`
#    - `result4: int` z mikrosekundą z `DATA`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = time(2, 56, 15)

# Oczekiwany wynik
# >>> result1
# 2
#
# >>> result2
# 56
#
# >>> result3
# 15
#
# >>> result4
# 0

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...

# Run Doctests
run_doctests(verbose=True)
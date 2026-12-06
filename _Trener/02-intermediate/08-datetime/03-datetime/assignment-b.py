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

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert type(result4) is int, \
'Variable `result4` has an invalid type; expected: `int`.'
>>> result4
2

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'

>>> assert type(result5) is int, \
'Variable `result5` has an invalid type; expected: `int`.'
>>> result5
56

>>> assert 'result6' in globals(), \
'Variable `result6` is not defined; assign result of your program to it.'

>>> assert result6 is not Ellipsis, \
'Variable `result6` has an invalid value; assign result of your program to it.'

>>> assert type(result6) is int, \
'Variable `result6` has an invalid type; expected: `int`.'
>>> result6
15

>>> assert 'result7' in globals(), \
'Variable `result7` is not defined; assign result of your program to it.'

>>> assert result7 is not Ellipsis, \
'Variable `result7` has an invalid value; assign result of your program to it.'

>>> assert type(result7) is int, \
'Variable `result7` has an invalid type; expected: `int`.'
>>> result7
0
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: int
result2: int
result3: int
result4: int
result5: int
result6: int
result7: int

# endregion

# Importy
from datetime import datetime

# Treść zadania
# 1. Użyj `DATA: datetime`
# 2. Zdefiniuj zmienne:
#    - `result1: int` z rokiem z `DATA`
#    - `result2: int` z miesiącem z `DATA`
#    - `result3: int` z dniem z `DATA`
#    - `result4: int` z godziną z `DATA`
#    - `result5: int` z minutą z `DATA`
#    - `result6: int` z sekundą z `DATA`
#    - `result7: int` z mikrosekundą z `DATA`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = datetime(1969, 7, 21, 2, 56, 15)

# Oczekiwany wynik
# >>> result1
# 1969
#
# >>> result2
# 7
#
# >>> result3
# 21
#
# >>> result4
# 2
#
# >>> result5
# 56
#
# >>> result6
# 15
#
# >>> result7
# 0

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...
result6 = ...
result7 = ...

# Run Doctests
run_doctests(verbose=True)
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
'Python 3.9+ required'

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is tuple, \
'Variable `result1` has an invalid type; expected: `tuple`.'

>>> assert result1 == (1, 2, 3), \
'Variable `result1` has invalid value, should be (1, 2, 3)'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is list, \
'Variable `result2` has an invalid type; expected: `list`.'

>>> assert result2 == [1, 2, 3], \
'Variable `result2` has invalid value, should be [1, 2, 3]'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is set, \
'Variable `result3` has an invalid type; expected: `set`.'

>>> assert result3 == {1, 2, 3}, \
'Variable `result3` has invalid value, should be {1, 2, 3}'

>>> from pprint import pprint
>>> pprint(result1)
(1, 2, 3)
>>> pprint(result2)
[1, 2, 3]
>>> pprint(result3)
{1, 2, 3}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: tuple[int,...]
result2: list[int]
result3: set[int]

# endregion

# Treść zadania
# 1. Zdefiniuj zmienną `result1` z wartością (1, 2, 3)
# 2. Zdefiniuj zmienną `result2` z wartością [1, 2, 3]
# 3. Zdefiniuj zmienną `result3` z wartością {1, 2, 3}
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result1
# (1, 2, 3)
#
# >>> result2
# [1, 2, 3]
#
# >>> result3
# {1, 2, 3}

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...

# Run Doctests
run_doctests(verbose=True)
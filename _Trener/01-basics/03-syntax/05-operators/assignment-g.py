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

>>> assert type(result1) is bool, \
'Variable `result1` has an invalid type; expected: `bool`.'

>>> assert result1 == False, \
'Variable `result1` has an invalid value; expected: `False`.'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is bool, \
'Variable `result2` has an invalid type; expected: `bool`.'

>>> assert result2 == False, \
'Variable `result2` has an invalid value; expected: `False`.'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is bool, \
'Variable `result3` has an invalid type; expected: `bool`.'

>>> assert result3 == True, \
'Variable `result3` has an invalid value; expected: `True`.'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert type(result4) is bool, \
'Variable `result4` has an invalid type; expected: `bool`.'

>>> assert result4 == True, \
'Variable `result4` has an invalid value; expected: `True`.'

>>> from pprint import pprint
>>> pprint(result1)
False
>>> pprint(result2)
False
>>> pprint(result3)
True
>>> pprint(result4)
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: bool
result2: bool
result3: bool
result4: bool

# endregion

# Treść zadania
# 1. Zdefiniuj zmienną `result1` z wynikiem sprawdzenia, czy 1 jest większe od 2
# 2. Zdefiniuj zmienną `result2` z wynikiem sprawdzenia, czy 1 jest większe lub równe 2
# 3. Zdefiniuj zmienną `result3` z wynikiem sprawdzenia, czy 1 jest mniejsze od 2
# 4. Zdefiniuj zmienną `result4` z wynikiem sprawdzenia, czy 1 jest mniejsze lub równe od 2
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result1
# False
#
# >>> result2
# False
#
# >>> result3
# True
#
# >>> result4
# True

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...

# Run Doctests
run_doctests(verbose=True)
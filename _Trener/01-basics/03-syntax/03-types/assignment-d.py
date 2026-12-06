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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is type, \
'Variable `result` has an invalid type; expected: `type`.'

>>> assert result is int, \
'Variable `result` has invalid value, should be int'

>>> from pprint import pprint
>>> pprint(result)
<class 'int'>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: type[int]

# endregion

# Treść zadania
# 1. Zdefiniuj zmienną `result` z rezultatem sprawdzania typu zmiennej DATA
# 2. Użyj `type()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = 1

# Oczekiwany wynik
# >>> result
# <class 'int'>

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
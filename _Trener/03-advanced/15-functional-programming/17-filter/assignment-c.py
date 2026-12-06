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

>>> from inspect import isfunction

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is filter, \
'Variable `result` has an invalid type; expected: `filter`.'

>>> result = tuple(result)

>>> assert all(type(x) in (int,float) for x in result), \
'All values in `result` should be either int or float'

>>> from pprint import pprint
>>> pprint(result, width=72, sort_dicts=False)
(0, 2.0, 4, 5.0)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: filter

# endregion

# Treść zadania
# 1. Zdefiniuj `result: filter` wartościami numerycznymi z `DATA`
# 2. Wartości numeryczne to tylko `int` i `float`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `filter()`
# - `isinstance()`
# - `type()`
# endregion

# Dane wejściowe
DATA = (0, True, 2.0, 'three', 4, 5.0, ['six'])

# Oczekiwany wynik
# >>> result
# (0, 2.0, 4, 5.0)

# Twoje rozwiązanie
def isnumeric(value):
    match value:
        case bool(): return False
        case int(): return True
        case float(): return True
        case _: return False

result = ...

# Run Doctests
run_doctests(verbose=True)
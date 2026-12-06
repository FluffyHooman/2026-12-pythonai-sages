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

>>> DATA.append('Mallory')

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is list, \
'Variable `result1` has an invalid type; expected: `list`.'

>>> assert 'Mallory' in result1, \
'Variable `result1` should contain `black`'

>>> assert result1 == DATA, \
'Variable `result1` should be identical to `data`'

>>> assert result1 is DATA, \
'Variable `result1` should be shallow copy of `data`'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is list, \
'Variable `result2` has an invalid type; expected: `list`.'

>>> assert 'Mallory' not in result2, \
'Variable `result2` should not contain `black`'

>>> assert result2 != DATA, \
'Variable `result2` should not be identical to `data`'

>>> assert result2 is not DATA, \
'Variable `result2` shouldn be deep copy of `data`'

>>> result1
['Alice', 'Bob', 'Carol', 'Mallory']

>>> result2
['Alice', 'Bob', 'Carol']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: list[str]
result2: list[str]

# endregion

# Treść zadania
# 1. Zdefiniuj `result1` z płytką kopią `data` (przez referencję)
# 2. Zdefiniuj `result2` z głęboką kopią `data` (przez wartość)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = ['Alice', 'Bob', 'Carol']

# Oczekiwany wynik
# >>> result1
# ['Alice', 'Bob', 'Carol']
#
# >>> result2
# ['Alice', 'Bob', 'Carol']

# Twoje rozwiązanie
result1 = ...
result2 = ...

# Run Doctests
run_doctests(verbose=True)
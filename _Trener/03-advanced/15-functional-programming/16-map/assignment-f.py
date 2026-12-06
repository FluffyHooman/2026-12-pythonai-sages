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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is map, \
'Variable `result` has an invalid type; expected: `map`.'

>>> result = tuple(result)

>>> assert all(type(x) is datetime for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `datetime`.'

>>> result  # doctest: +NORMALIZE_WHITESPACE
(datetime.datetime(1957, 10, 4, 19, 28, 34),
 datetime.datetime(1961, 4, 12, 6, 7),
 datetime.datetime(1969, 7, 21, 2, 56, 15))
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: map

# endregion

# Importy
from datetime import datetime

# Treść zadania
# 1. Zdefiniuj `result: map` ze sparsowanymi datami `DATA`
# 2. Użyj `map()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `for ... in`
# - nested `try ... except`
# - `FORMATS = []`
# - `for fmt in FORMATS`
# - helper function
# - 24-hour clock
# - `map(func, iterable1, iterable1)`
# endregion

# Dane wejściowe
DATA = [
    'Oct 4, 1957 19:28:34',  # Sputnik launch (first satellite in space)
    'April 12, 1961 6:07',  # Gagarin launch (first human in space)
    'July 21, 1969 2:56:15',  # Armstrong first step on the Moon
]

FORMATS = [
    '%b %d, %Y %H:%M:%S',
    '%B %d, %Y %H:%M',
    '%B %d, %Y %H:%M:%S',
]

# Oczekiwany wynik
# >>> result
# (datetime.datetime(1957, 10, 4, 19, 28, 34),
#  datetime.datetime(1961, 4, 12, 6, 7),
#  datetime.datetime(1969, 7, 21, 2, 56, 15))

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
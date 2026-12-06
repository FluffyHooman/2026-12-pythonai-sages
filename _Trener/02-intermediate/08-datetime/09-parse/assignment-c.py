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

>>> from pprint import pprint
>>> result = list(result)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is datetime for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `datetime`.'

>>> pprint(result, width=30)
[datetime.datetime(1969, 7, 21, 0, 0),
 datetime.datetime(1969, 7, 22, 0, 0),
 datetime.datetime(1969, 7, 23, 0, 0)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[date]

# endregion

# Importy
from datetime import date, datetime

# Treść zadania
# 1. Zdefiniuj `result: list[datetime]` ze sparsowanymi datami `DATA`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `for ... in`
# - `try ... except`
# - `dt.strptime()`
# - `list.append()`
# endregion

# Dane wejściowe
DATA = [
    'July 21st, 1969',
    'July 22nd, 1969',
    'July 23rd, 1969',
]

# Oczekiwany wynik
# >>> result
# [datetime.datetime(1969, 7, 21, 0, 0),
#  datetime.datetime(1969, 7, 22, 0, 0),
#  datetime.datetime(1969, 7, 23, 0, 0)]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
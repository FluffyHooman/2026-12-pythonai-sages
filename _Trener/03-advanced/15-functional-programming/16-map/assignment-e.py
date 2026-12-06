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

>>> assert all(type(x) is date for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `date`.'

>>> from pprint import pprint
>>> pprint(result, width=79, sort_dicts=False)
(datetime.date(1961, 4, 12), datetime.date(1969, 7, 21))
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: map

# endregion

# Importy
from datetime import date

# Treść zadania
# 1. Zdefiniuj `result: map` ze sparsowanymi datami `DATA`
# 2. Użyj `map()` oraz `datetime.fromisoformat()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `map()`
# - `datetime.fromisoformat()`
# endregion

# Dane wejściowe
DATA = (
    '1961-04-12',
    '1969-07-21',
)

# Oczekiwany wynik
# >>> result
# (datetime.date(1961, 4, 12), datetime.date(1969, 7, 21))

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert type(result)
>>> assert -1 not in result
>>> assert 0 in result
>>> assert 12 not in result
>>> assert 13 not in result
>>> assert result[0] == 'January'

>>> assert all(type(x) is int for x in result.keys())
>>> assert all(type(x) is str for x in result.values())

>>> from pprint import pprint
>>> pprint(result, width=30, sort_dicts=False)
{0: 'January',
 1: 'February',
 2: 'March',
 3: 'April',
 4: 'May',
 5: 'June',
 6: 'July',
 7: 'August',
 8: 'September',
 9: 'October',
 10: 'November',
 11: 'December'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[int,str]

# endregion

# Treść zadania
# 1. Przekonwertuj `DATA` w słownik:
#    - klucz: int - numer miesiąca
#    - wartość: str - nazwa miesiąca
# 2. Użyj `enumerate()` i dict comprehension
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict()`
# - `enumerate()`
# endregion

# Dane wejściowe
DATA = [
    'January',
    'February',
    'March',
    'April',
    'May',
    'June',
    'July',
    'August',
    'September',
    'October',
    'November',
    'December',
]

# Oczekiwany wynik
# >>> result
# {0: 'January',
#  1: 'February',
#  2: 'March',
#  3: 'April',
#  4: 'May',
#  5: 'June',
#  6: 'July',
#  7: 'August',
#  8: 'September',
#  9: 'October',
#  10: 'November',
#  11: 'December'}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
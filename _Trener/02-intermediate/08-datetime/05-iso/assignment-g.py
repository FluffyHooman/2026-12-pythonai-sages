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

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is datetime for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `datetime`.'

>>> pprint(result, width=30)
[datetime.datetime(1961, 4, 12, 6, 7),
 datetime.datetime(1961, 4, 12, 6, 7)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[datetime]

# endregion

# Importy
from datetime import datetime

# Treść zadania
# 1. Zdefiniuj `result: list[datetime]` ze sparsowanymi datami `DATA`
# 2. Skorzystaj z rozwinięcia listowego oraz `datetime.fromisoformat()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `datetime.isoformat()`
# - `[x for x in DATA]`
# endregion

# Dane wejściowe
DATA = [
    '1961-04-12 06:07',
    '1961-04-12 06:07:00',
]

# Oczekiwany wynik
# [datetime.datetime(1961, 4, 12, 6, 7),
#  datetime.datetime(1961, 4, 12, 6, 7)]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
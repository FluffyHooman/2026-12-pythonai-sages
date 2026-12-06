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

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> result.keys()
dict_keys(['years', 'months', 'days', 'hours', 'minutes', 'seconds'])

>>> assert all(type(value) is int for value in result.values()), \
'Variable `result.values()` has elements of an invalid type; all items should be: `int`.'

>>> result  # doctest: +NORMALIZE_WHITESPACE
{'years': 8,
 'months': 3,
 'days': 8,
 'hours': 20,
 'minutes': 49,
 'seconds': 15}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, int]

# endregion

# Importy
from datetime import timedelta

# Treść zadania
# 1. Zmienna `DATA`, to czas który upłynął między startem Gagarina
#    a pierwszym krokiem Armstronga na Księżycu
# 2. Uwzględnij założenie:
#    - rok = 365.25 dni
#    - miesiąc = 30.4375 dni
# 3. Zdefiniuj `result: dict[str, int]` reprezentujący okres
# 4. Wynik powinien być: 8 years, 3 months, 8 days, 20 hours, 49 minutes, 15 seconds
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
SECOND = 1
MINUTE = 60 * SECOND
HOUR = 60 * MINUTE
DAY = 24 * HOUR
MONTH = 30.4375 * DAY
YEAR = 365.25 * DAY

DATA = timedelta(days=3022, seconds=15555)

# Oczekiwany wynik
# >>> result
# {'years': 8,
#  'months': 3,
#  'days': 8,
#  'hours': 20,
#  'minutes': 49,
#  'seconds': 15}

# Twoje rozwiązanie
result = {
    'years': ...,
    'months': ...,
    'days': ...,
    'hours': ...,
    'minutes': ...,
    'seconds': ...,
}

# Run Doctests
run_doctests(verbose=True)
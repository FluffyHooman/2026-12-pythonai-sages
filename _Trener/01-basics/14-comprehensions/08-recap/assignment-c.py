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

>>> type(result)
<class 'dict'>
>>> '00' not in result
True
>>> '13' not in result
True
>>> result['01'] == 'January'
True

>>> assert all(type(x) is str for x in result.keys())
>>> assert all(type(x) is str for x in result.values())
>>> assert all(len(x) == 2 for x in result.keys())

>>> pprint(result)
{'01': 'January',
 '02': 'February',
 '03': 'March',
 '04': 'April',
 '05': 'May',
 '06': 'June',
 '07': 'July',
 '08': 'August',
 '09': 'September',
 '10': 'October',
 '11': 'November',
 '12': 'December'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str,str]

# endregion

# Treść zadania
# 1. Zdefiniuj `result: dict` z `DATA` przekonwertowanym w:
#    - klucz: numer miesiąca
#    - wartość: nazwa miesiąca
# 2. Numer miesiąca ma być dwuznakowym stringiem (wypełnij zerem)
# 3. Użyj rozwinięcia słownikowego
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `f'{number:02}'`
# - `str.zfill()`
# endregion

# Dane wejściowe
DATA = [
    (1, 'January'),
    (2, 'February'),
    (3, 'March'),
    (4, 'April'),
    (5, 'May'),
    (6, 'June'),
    (7, 'July'),
    (8, 'August'),
    (9, 'September'),
    (10, 'October'),
    (11, 'November'),
    (12, 'December'),
]

# Oczekiwany wynik
# >>> result
# {'01': 'January',
#  '02': 'February',
#  '03': 'March',
#  '04': 'April',
#  '05': 'May',
#  '06': 'June',
#  '07': 'July',
#  '08': 'August',
#  '09': 'September',
#  '10': 'October',
#  '11': 'November',
#  '12': 'December'}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
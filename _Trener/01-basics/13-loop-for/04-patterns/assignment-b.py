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

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is tuple for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `tuple`.'

>>> assert len(result) == 12, \
'Variable `result` has an invalid length; expected: `12`.'

>>> assert all(i>0 for i,month in result), \
'Month number must be greater than 0'

>>> assert all(i<13 for i,month in result), \
'Month number must be less than 13'

>>> from pprint import pprint
>>> pprint(result, width=79, sort_dicts=False)
[(1, 'January'),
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
 (12, 'December')]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[tuple]

# endregion

# Treść zadania
# 1. Przekonwertuj `MONTHS` do listy krotek z numerami i nazwami miesięcy
# 2. Zdefiniuj zmienną `result` z rozwiązaniem:
#    - pierwszy element: numer miesiąca (od 1 do 12)
#    - drugi element: nazwa miesiąca (January, February, March, ...)
# 3. Numery miesięcy zaczynają się od 1
# 4. Użyj wzorca `for-enumerate`
# 5. Nie używaj wbudowanej funkcji `enumerate()`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
MONTHS = [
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
# [(1, 'January'),
#  (2, 'February'),
#  (3, 'March'),
#  (4, 'April'),
#  (5, 'May'),
#  (6, 'June'),
#  (7, 'July'),
#  (8, 'August'),
#  (9, 'September'),
#  (10, 'October'),
#  (11, 'November'),
#  (12, 'December')]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
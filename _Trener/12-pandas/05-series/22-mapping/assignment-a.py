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

>>> assert type(result) is pd.Series, \
'Variable `result` has an invalid type; expected: `pd.Series`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result
0    0 days 00:10:00
1    0 days 00:10:00
2    0 days 00:10:00
3    0 days 00:10:20
4    0 days 01:20:30
5    1 days 02:30:40
6    0 days 01:20:00
7    0 days 01:20:00
8    0 days 01:00:00
9    0 days 02:00:00
10   3 days 01:00:00
11               NaT
dtype: timedelta64[us]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.Series

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Zdefiniuj zmienną `result` z wynikiem
#    aplikacji funkcji `pd.to_timedelta` do każdego elementu `DATA`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = pd.Series([
    '10 m',
    '10 min',
    '10 minutes',

    '10m 20s',
    '1h 20m 30s',
    '1d 2h 30m 40s',

    '1 hour 20 minutes',
    '1 hours 20 minutes',

    '01:00:00',
    '02:00:00',
    '3d 01:00:00',

    None,
])

# Oczekiwany wynik
# >>> result
# 0    0 days 00:10:00
# 1    0 days 00:10:00
# 2    0 days 00:10:00
# 3    0 days 00:10:20
# 4    0 days 01:20:30
# 5    1 days 02:30:40
# 6    0 days 01:20:00
# 7    0 days 01:20:00
# 8    0 days 01:00:00
# 9    0 days 02:00:00
# 10   3 days 01:00:00
# 11               NaT
# dtype: timedelta64[us]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
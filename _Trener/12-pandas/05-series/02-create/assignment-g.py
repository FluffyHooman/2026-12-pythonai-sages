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

>>> assert len(result) == 5, \
'Variable `result` has an invalid length; expected: `5`.'

>>> assert result.dtype.name == 'object', \
'Series `result` has an invalid dtype; expected: `object`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result
0    2001-01-01 01:01:01+00:00
1    2002-02-02 02:02:02+00:00
2    2003-03-03 03:03:03+01:00
3    2004-04-04 04:04:04+02:00
4    2005-05-05 05:05:05+01:00
dtype: object
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.Series

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Użyj `DATA`, aby stworzyć `pd.Series`
# 2. Zdefiniuj zmienną `result` z rozwiązaniem
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    pd.Timestamp('2001-01-01 01:01:01', tz='UTC'),
    pd.Timestamp('2002-02-02 02:02:02', tz='GMT'),
    pd.Timestamp('2003-03-03 03:03:03', tz='Europe/Warsaw'),
    pd.Timestamp('2004-04-04 04:04:04', tz='Poland'),
    pd.Timestamp('2005-05-05 05:05:05', tz='Etc/GMT-1'),
]

# Oczekiwany wynik
# >>> result
# 0    2001-01-01 01:01:01+00:00
# 1    2002-02-02 02:02:02+00:00
# 2    2003-03-03 03:03:03+01:00
# 3    2004-04-04 04:04:04+02:00
# 4    2005-05-05 05:05:05+01:00
# dtype: object

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
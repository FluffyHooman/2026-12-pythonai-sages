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

>>> assert type(result) is pd.DataFrame, \
'Variable `result` has an invalid type; expected: `pd.DataFrame`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result  # doctest: +NORMALIZE_WHITESPACE
      id   period          datetime   network  item           type  duration  year     month
0      0  1999-11  1999-10-15 06:58  T-Mobile  data           data      34.5  1999  November
1      1  1999-11  1999-10-15 06:58    Orange  call         mobile      13.0  1999  November
2      2  1999-11  1999-10-15 14:46      Play  call         mobile      23.0  1999  November
3      3  1999-11  1999-10-15 14:48      Plus  call         mobile       4.0  1999  November
4      4  1999-11  1999-10-15 17:27  T-Mobile  call         mobile       4.0  1999  November
..   ...      ...               ...       ...   ...            ...       ...   ...       ...
825  825  2000-03  2000-03-13 00:38      AT&T   sms  international       1.0  2000     March
826  826  2000-03  2000-03-13 00:39    Orange   sms         mobile       1.0  2000     March
827  827  2000-03  2000-03-13 06:58    Orange  data           data      34.5  2000     March
828  828  2000-03  2000-03-14 00:13      AT&T   sms  international       1.0  2000     March
829  829  2000-03  2000-03-14 00:16      AT&T   sms  international       1.0  2000     March
<BLANKLINE>
[830 rows x 9 columns]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Wczytaj dane z `DATA` jako `df: pd.DataFrame`
# 2. Dodaj kolumnę `year` i `month` poprzez sparsowanie kolumny `period`
# 3. Nazwa miesiąca musi być ciągiem znaków, a nie liczbą (i.e. 'January', 'May')
# 4. Example: jeżeli kolumna `period` jest "2015-01", to `year`: 2015, `month`: January
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `Series.str.split(expand=True)`
# - `df[ ['A', 'B'] ] = ...`
# endregion

# Dane wejściowe
DATA = 'https://python3.info/_static/phones-pl.csv'

MONTHS = {
    1: 'January',
    2: 'February',
    3: 'March',
    4: 'April',
    5: 'May',
    6: 'June',
    7: 'July',
    8: 'August',
    9: 'September',
    10: 'October',
    11: 'November',
    12: 'December',
}

# Oczekiwany wynik
# >>> result  # doctest: +NORMALIZE_WHITESPACE
#       id   period          datetime   network  item           type  duration  year     month
# 0      0  1999-11  1999-10-15 06:58  T-Mobile  data           data      34.5  1999  November
# 1      1  1999-11  1999-10-15 06:58    Orange  call         mobile      13.0  1999  November
# 2      2  1999-11  1999-10-15 14:46      Play  call         mobile      23.0  1999  November
# 3      3  1999-11  1999-10-15 14:48      Plus  call         mobile       4.0  1999  November
# 4      4  1999-11  1999-10-15 17:27  T-Mobile  call         mobile       4.0  1999  November
# ..   ...      ...               ...       ...   ...            ...       ...   ...       ...
# 825  825  2000-03  2000-03-13 00:38      AT&T   sms  international       1.0  2000     March
# 826  826  2000-03  2000-03-13 00:39    Orange   sms         mobile       1.0  2000     March
# 827  827  2000-03  2000-03-13 06:58    Orange  data           data      34.5  2000     March
# 828  828  2000-03  2000-03-14 00:13      AT&T   sms  international       1.0  2000     March
# 829  829  2000-03  2000-03-14 00:16      AT&T   sms  international       1.0  2000     March
# <BLANKLINE>
# [830 rows x 9 columns]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> result  # doctest: +NORMALIZE_WHITESPACE
datetime
2019-09-28 00:00:00+00:00    1
2019-09-28 01:00:00+00:00    1
2019-09-28 02:00:00+00:00    1
2019-09-28 03:00:00+00:00    1
2019-09-28 04:00:00+00:00    0
2019-09-28 05:00:00+00:00    0
2019-09-28 06:00:00+00:00    0
2019-09-28 07:00:00+00:00    0
2019-09-28 08:00:00+00:00    0
2019-09-28 09:00:00+00:00    0
2019-09-28 10:00:00+00:00    0
2019-09-28 11:00:00+00:00    0
2019-09-28 12:00:00+00:00    1
2019-09-28 13:00:00+00:00    1
2019-09-28 14:00:00+00:00    1
2019-09-28 15:00:00+00:00    1
2019-09-28 16:00:00+00:00    1
2019-09-28 17:00:00+00:00    1
2019-09-28 18:00:00+00:00    1
2019-09-28 19:00:00+00:00    1
2019-09-28 20:00:00+00:00    1
2019-09-28 21:00:00+00:00    1
2019-09-28 22:00:00+00:00    1
2019-09-28 23:00:00+00:00    1
Freq: h, Name: value, dtype: int64
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.Series

# endregion

# Importy
import pandas as pd
import matplotlib.pyplot as plt

# Treść zadania
# 1. Wczytaj dane z `DATA` jako `df: pd.DataFrame`
# 2. Wybierz arkusz `Luminance`
# 3. Sparsuj kolumny z datami
# 4. Wybierz pożądaną datę i lokację, następnie próbkuj co godzinę
# 5. Aktywność jest gdy `Luminance` jest różna od zera
# 6. Wyświetl wykres (line) z godzinami aktywności w dla lokacji "Sleeping Quarters upper"
# 7. Łatwe: dla dnia 2019-09-28
# 8. Zaawansowane: dla wszystkich dni, jako subplot
# 9. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `pd.Series.apply(np.sign)` :ref:`Numpy signum`
# - `pd.Series.resample('H').sum()`
# endregion

# Dane wejściowe
DATA = 'https://python3.info/_static/aatc-mission-exp12.xlsx'
WHERE = 'Sleeping Quarters upper'
WHEN = '2019-09-28'

def active(value: int) -> int:
    if value == 0:
        return 0
    else:
        return 1

# Oczekiwany wynik
# >>> result
#     datetime
#     2019-09-28 00:00:00+00:00    1
#     2019-09-28 01:00:00+00:00    1
#     2019-09-28 02:00:00+00:00    1
#     2019-09-28 03:00:00+00:00    1
#     2019-09-28 04:00:00+00:00    0
#     2019-09-28 05:00:00+00:00    0
#     2019-09-28 06:00:00+00:00    0
#     2019-09-28 07:00:00+00:00    0
#     2019-09-28 08:00:00+00:00    0
#     2019-09-28 09:00:00+00:00    0
#     2019-09-28 10:00:00+00:00    0
#     2019-09-28 11:00:00+00:00    0
#     2019-09-28 12:00:00+00:00    1
#     2019-09-28 13:00:00+00:00    1
#     2019-09-28 14:00:00+00:00    1
#     2019-09-28 15:00:00+00:00    1
#     2019-09-28 16:00:00+00:00    1
#     2019-09-28 17:00:00+00:00    1
#     2019-09-28 18:00:00+00:00    1
#     2019-09-28 19:00:00+00:00    1
#     2019-09-28 20:00:00+00:00    1
#     2019-09-28 21:00:00+00:00    1
#     2019-09-28 22:00:00+00:00    1
#     2019-09-28 23:00:00+00:00    1
#     Freq: h, Name: value, dtype: int64

# Twoje rozwiązanie
result = (
    pd
    .read_excel(
        io=DATA,
        header=1,
        index_col=0,
        sheet_name='Luminance',
        parse_dates=['datetime'])
    .query('location == @WHERE and date == @WHEN')
    .loc[:, 'value']
    .map(active)
    .resample('h')
    .sum()
)

# Run Doctests
run_doctests(verbose=True)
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

>>> result[['firstname', 'lastname', 'birthdate']]  # doctest: +NORMALIZE_WHITESPACE
  firstname   lastname  birthdate
0      Mark     Watney 1994-10-12
1   Melissa      Lewis 1995-07-07
2      Rick   Martinez 1996-01-21
3      Alex      Vogel 1994-11-15
4      Beth  Johanssen 2006-05-09
5     Chris       Beck 1999-08-02
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Wczytaj dane z `DATA` jako `df: pd.DataFrame`
# 2. Przekonwertuj polskie nazwy miesięcy na angielskie
# 3. Sparsuj daty do obiektów `datetime`
# 4. Wybierz kolumny ['firstname', 'lastname', 'birthdate']
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `pd.Series.replace(regex=True)`
# - `pd.to_datetime()`
# endregion

# Dane wejściowe
DATA = 'https://python3.info/_static/martian-pl.csv'

MONTHS_PLEN = {'styczeń': 'January',
               'luty': 'February',
               'marzec': 'March',
               'kwiecień': 'April',
               'maj': 'May',
               'czerwiec': 'June',
               'lipiec': 'July',
               'sierpień': 'August',
               'wrzesień': 'September',
               'październik': 'October',
               'listopad': 'November',
               'grudzień': 'December'}

# Oczekiwany wynik
# >>> result[['firstname', 'lastname', 'birthdate']]  # doctest: +NORMALIZE_WHITESPACE
#   firstname   lastname  birthdate
# 0      Mark     Watney 1994-10-12
# 1   Melissa      Lewis 1995-07-07
# 2      Rick   Martinez 1996-01-21
# 3      Alex      Vogel 1994-11-15
# 4      Beth  Johanssen 2006-05-09
# 5     Chris       Beck 1999-08-02

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
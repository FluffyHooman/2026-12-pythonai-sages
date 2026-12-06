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

>>> with sqlite3.connect(FILE) as db:
...     result = pd.read_sql_query('SELECT * FROM users', db, index_col='id')

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result  # doctest: +NORMALIZE_WHITESPACE
   firstname    lastname  age                email   lastlogin  is_active              groups
id
1      Alice     Apricot   30    alice@example.com  2000-01-01          1         users;staff
2        Bob  Blackthorn   31      bob@example.com  2000-01-02          1         users;staff
3      Carol        Corn   32    carol@example.com  2000-01-03          1               users
4       Dave      Durian   33     dave@example.org  2000-01-04          1               users
5        Eve  Elderberry   34      eve@example.org  2000-01-05          1  users;staff;admins
6    Mallory       Melon   15  mallory@example.net         NaN          0                 NaN

>>> from os import remove
>>> remove(FILE)
"""
from doctest import testmod as run_doctests

# endregion

# Importy
from urllib.request import urlopen
import sqlite3
import pandas as pd

# Treść zadania
# 1. Wyeksportuj dane z `data` do pliku `FILE`
# 2. Dane mają być w formacie SQL (tabela `users`)
# 3. Użyj modułu sqlite3
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = 'https://python3.info/_static/example.db'
FILE = r'_temporary.db'

with urlopen(DATA) as response, open(FILE, mode='wb') as database:
    database.write(response.read())

with sqlite3.connect(FILE) as db:
    data = pd.read_sql_query('SELECT * FROM users', db, index_col='id')

# Oczekiwany wynik
# >>> result
#    firstname    lastname  age                email   lastlogin  is_active              groups
# id
# 1      Alice     Apricot   30    alice@example.com  2000-01-01          1         users;staff
# 2        Bob  Blackthorn   31      bob@example.com  2000-01-02          1         users;staff
# 3      Carol        Corn   32    carol@example.com  2000-01-03          1               users
# 4       Dave      Durian   33     dave@example.org  2000-01-04          1               users
# 5        Eve  Elderberry   34      eve@example.org  2000-01-05          1  users;staff;admins
# 6    Mallory       Melon   15  mallory@example.net         NaN          0                 NaN

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
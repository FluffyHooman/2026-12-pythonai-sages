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
                    firstname    lastname  age
email
alice@example.com       Alice     Apricot   30
bob@example.com           Bob  Blackthorn   31
carol@example.com       Carol        Corn   32
dave@example.org         Dave      Durian   33
eve@example.org           Eve  Elderberry   34
mallory@example.net   Mallory       Melon   15
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Wczytaj dane `DATA` w formacie Excel do Pandas DataFrame
# 2. Wczytaj arkusz o nazwie `users`
# 3. Użyj `NAMES` jako nazw kolumn
# 4. Wczytaj tylko kolumny: 'firstname', 'lastname', 'age', 'email'
# 5. Ustaw `email` jako kolumnę indeksu
# 6. Pomiń pierwszy wiersz
# 7. Zdefiniuj zmienną `result` z rozwiązaniem
# 8. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `DataFrame.read_csv()`
# endregion

# Dane wejściowe
DATA = 'https://python3.info/_static/example.xlsx'

NAMES = [
    'firstname',
    'lastname',
    'age',
    'email',
    'lastlogin',
    'is_active',
    'groups',
]

# Oczekiwany wynik
# >>> result
#                     firstname    lastname  age
# email
# alice@example.com       Alice     Apricot   30
# bob@example.com           Bob  Blackthorn   31
# carol@example.com       Carol        Corn   32
# dave@example.org         Dave      Durian   33
# eve@example.org           Eve  Elderberry   34
# mallory@example.net   Mallory       Melon   15

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
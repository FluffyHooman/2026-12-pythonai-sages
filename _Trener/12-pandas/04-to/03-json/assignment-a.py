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

>>> from os import remove
>>> result = open(FILE).read()

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> from pprint import pprint
>>> print(result)  # doctest: +NORMALIZE_WHITESPACE
{"firstname":{"0":"Alice","1":"Bob","2":"Carol","3":"Dave","4":"Eve","5":"Mallory"},"lastname":{"0":"Apricot","1":"Blackthorn","2":"Corn","3":"Durian","4":"Elderberry","5":"Melon"},"age":{"0":30,"1":31,"2":32,"3":33,"4":34,"5":15},"email":{"0":"alice@example.com","1":"bob@example.com","2":"carol@example.com","3":"dave@example.org","4":"eve@example.org","5":"mallory@example.net"},"lastlogin":{"0":"2000-01-01","1":"2000-01-02","2":"2000-01-03","3":"2000-01-04","4":"2000-01-05","5":null},"is_active":{"0":true,"1":true,"2":true,"3":true,"4":true,"5":false},"groups":{"0":"users;staff","1":"users;staff","2":"users","3":"users","4":"users;staff;admins","5":null}}

>>> remove(FILE)
"""
from doctest import testmod as run_doctests

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Wyeksportuj dane z `data` do pliku `FILE`
# 2. Dane mają być w formacie JSON
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = 'https://python3.info/_static/example.json'
FILE = r'_temporary.json'

data = pd.read_json(DATA)

# Oczekiwany wynik
# >>> result
# {"firstname":{"0":"Alice","1":"Bob","2":"Carol","3":"Dave","4":"Eve","5":"Mallory"},"lastname":{"0":"Apricot","1":"Blackthorn","2":"Corn","3":"Durian","4":"Elderberry","5":"Melon"},"age":{"0":30,"1":31,"2":32,"3":33,"4":34,"5":15},"email":{"0":"alice@example.com","1":"bob@example.com","2":"carol@example.com","3":"dave@example.org","4":"eve@example.org","5":"mallory@example.net"},"lastlogin":{"0":"2000-01-01","1":"2000-01-02","2":"2000-01-03","3":"2000-01-04","4":"2000-01-05","5":null},"is_active":{"0":true,"1":true,"2":true,"3":true,"4":true,"5":false},"groups":{"0":"users;staff","1":"users;staff","2":"users","3":"users","4":"users;staff;admins","5":null}}

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
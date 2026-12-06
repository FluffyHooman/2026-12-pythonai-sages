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
  firstname    lastname  age                email   lastlogin  is_active              groups
0     Alice     Apricot   30    alice@example.com  2000-01-01       True         users;staff
1       Bob  Blackthorn   31      bob@example.com  2000-01-02       True         users;staff
2     Carol        Corn   32    carol@example.com  2000-01-03       True               users
3      Dave      Durian   33     dave@example.org  2000-01-04       True               users
4       Eve  Elderberry   34      eve@example.org  2000-01-05       True  users;staff;admins
5   Mallory       Melon   15  mallory@example.net         NaN      False                 NaN
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
from io import StringIO
import pandas as pd

# Treść zadania
# 1. Wczytaj dane z `DATA` jako `pd.DataFrame`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `python -m pip install --upgrade lxml`
# endregion

# Dane wejściowe
DATA = """<?xml version="1.0" encoding="UTF-8"?>
<users>
  <user>
    <firstname>Alice</firstname>
    <lastname>Apricot</lastname>
    <age>30</age>
    <email>alice@example.com</email>
    <lastlogin>2000-01-01</lastlogin>
    <is_active>True</is_active>
    <groups>users;staff</groups>
  </user>
  <user>
    <firstname>Bob</firstname>
    <lastname>Blackthorn</lastname>
    <age>31</age>
    <email>bob@example.com</email>
    <lastlogin>2000-01-02</lastlogin>
    <is_active>True</is_active>
    <groups>users;staff</groups>
  </user>
  <user>
    <firstname>Carol</firstname>
    <lastname>Corn</lastname>
    <age>32</age>
    <email>carol@example.com</email>
    <lastlogin>2000-01-03</lastlogin>
    <is_active>True</is_active>
    <groups>users</groups>
  </user>
  <user>
    <firstname>Dave</firstname>
    <lastname>Durian</lastname>
    <age>33</age>
    <email>dave@example.org</email>
    <lastlogin>2000-01-04</lastlogin>
    <is_active>True</is_active>
    <groups>users</groups>
  </user>
  <user>
    <firstname>Eve</firstname>
    <lastname>Elderberry</lastname>
    <age>34</age>
    <email>eve@example.org</email>
    <lastlogin>2000-01-05</lastlogin>
    <is_active>True</is_active>
    <groups>users;staff;admins</groups>
  </user>
  <user>
    <firstname>Mallory</firstname>
    <lastname>Melon</lastname>
    <age>15</age>
    <email>mallory@example.net</email>
    <lastlogin></lastlogin>
    <is_active>False</is_active>
    <groups></groups>
  </user>
</users>
"""

# Oczekiwany wynik
# >>> result
#   firstname    lastname  age                email   lastlogin  is_active              groups
# 0     Alice     Apricot   30    alice@example.com  2000-01-01       True         users;staff
# 1       Bob  Blackthorn   31      bob@example.com  2000-01-02       True         users;staff
# 2     Carol        Corn   32    carol@example.com  2000-01-03       True               users
# 3      Dave      Durian   33     dave@example.org  2000-01-04       True               users
# 4       Eve  Elderberry   34      eve@example.org  2000-01-05       True  users;staff;admins
# 5   Mallory       Melon   15  mallory@example.net         NaN      False                 NaN

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
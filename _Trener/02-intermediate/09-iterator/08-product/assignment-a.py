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

>>> assert type(result) is product, \
'Variable `result` has an invalid type; expected: `product`.'

>>> result = list(result)

>>> from pprint import pprint
>>> pprint(result, width=72, sort_dicts=False)
[('Alice', 'Apricot', 30),
 ('Alice', 'Apricot', 31),
 ('Alice', 'Apricot', 32),
 ('Alice', 'Blackthorn', 30),
 ('Alice', 'Blackthorn', 31),
 ('Alice', 'Blackthorn', 32),
 ('Alice', 'Corn', 30),
 ('Alice', 'Corn', 31),
 ('Alice', 'Corn', 32),
 ('Bob', 'Apricot', 30),
 ('Bob', 'Apricot', 31),
 ('Bob', 'Apricot', 32),
 ('Bob', 'Blackthorn', 30),
 ('Bob', 'Blackthorn', 31),
 ('Bob', 'Blackthorn', 32),
 ('Bob', 'Corn', 30),
 ('Bob', 'Corn', 31),
 ('Bob', 'Corn', 32),
 ('Carol', 'Apricot', 30),
 ('Carol', 'Apricot', 31),
 ('Carol', 'Apricot', 32),
 ('Carol', 'Blackthorn', 30),
 ('Carol', 'Blackthorn', 31),
 ('Carol', 'Blackthorn', 32),
 ('Carol', 'Corn', 30),
 ('Carol', 'Corn', 31),
 ('Carol', 'Corn', 32)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: product

# endregion

# Importy
from itertools import product

# Treść zadania
# 1. Zdefiniuj zmienną `result` z wygenerowanymi danymi testowymi
# 2. Użyj funkcji `itertools.product()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
FIRSTNAMES = ['Alice', 'Bob', 'Carol']
LASTNAMES = ['Apricot', 'Blackthorn', 'Corn']
AGES = [30, 31, 32]

# Oczekiwany wynik
# >>> result
# [('Alice', 'Apricot', 30),
#  ('Alice', 'Apricot', 31),
#  ('Alice', 'Apricot', 32),
#  ...
#  ('Carol', 'Corn', 31),
#  ('Carol', 'Corn', 32)]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
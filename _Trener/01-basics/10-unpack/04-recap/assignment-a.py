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

>>> from pprint import pprint

>>> assert train is not Ellipsis, \
'Variable `train` has an invalid value; assign result of your program to it.'

>>> assert type(train) is list, \
'Variable `train` has an invalid type; expected: `list`.'

>>> assert all(type(x) is tuple for x in train), \
'Variable `train` has elements of an invalid type; all items should be: `tuple`.'

>>> assert test is not Ellipsis, \
'Variable `test` has an invalid value; assign result of your program to it.'

>>> assert type(test) is list, \
'Variable `test` has an invalid type; expected: `list`.'

>>> assert all(type(x) is tuple for x in test), \
'Variable `test` has elements of an invalid type; all items should be: `tuple`.'

>>> pprint(train, width=30)
[('Alice', 'Apricot', 30),
 ('Bob', 'Blackthorn', 31),
 ('Carol', 'Corn', 32),
 ('Dave', 'Durian', 33)]

>>> pprint(test, width=30)
[('Eve', 'Elderberry', 34),
 ('Mallory', 'Melon', 15)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
train: list[tuple[str,str,int]]
test: list[tuple[str,str,int]]

# endregion

# Treść zadania
# 1. Oddziel nagłówek od wierszy
# 2. Zdefiniuj `train` z pierwszymi 70% wierszami
# 3. Zdefiniuj `test` z ostatnimi 30% wierszami
# 4. Użyj slice, tj. `list[start:stop:step]`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
RATIO = 0.70  # 70%

DATA = [
    ('firstname', 'lastname', 'age'),
    ('Alice', 'Apricot', 30),
    ('Bob', 'Blackthorn', 31),
    ('Carol', 'Corn', 32),
    ('Dave', 'Durian', 33),
    ('Eve', 'Elderberry', 34),
    ('Mallory', 'Melon', 15),
]

header = DATA[0]
rows = DATA[1:]

# Oczekiwany wynik
# >>> train
# [('Alice', 'Apricot', 30),
#  ('Bob', 'Blackthorn', 31),
#  ('Carol', 'Corn', 32),
#  ('Dave', 'Durian', 33)]
#
# >>> test
# [('Eve', 'Elderberry', 34),
#  ('Mallory', 'Melon', 15)]

# Twoje rozwiązanie
train = ...
test = ...

# Run Doctests
run_doctests(verbose=True)
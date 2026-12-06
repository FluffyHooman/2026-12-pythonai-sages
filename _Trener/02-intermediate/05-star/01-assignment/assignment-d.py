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

>>> assert header is not Ellipsis, \
'Variable `header` has an invalid value; assign result of your program to it.'

>>> assert rows is not Ellipsis, \
'Variable `rows` has an invalid value; assign result of your program to it.'

>>> assert len(header) > 0, \
'Variable `header` has an invalid length; expected more than zero elements.'

>>> assert len(rows) > 0, \
'Variable `rows` has an invalid length; expected more than zero elements.'

>>> assert type(header) is tuple, \
'Variable `header` has an invalid type; expected: `tuple`.'

>>> assert type(rows) is list, \
'Variable `rows` has an invalid type; expected: `list`.'

>>> assert all(type(x) is str for x in header), \
'Variable `header` has elements of an invalid type; all items should be: `str`.'

>>> assert all(type(x) is tuple for x in rows), \
'Variable `rows` has elements of an invalid type; all items should be: `tuple`.'

>>> header
('firstname', 'lastname', 'age')

>>> from pprint import pprint
>>> pprint(rows)
[('Alice', 'Apricot', 30),
 ('Bob', 'Blackthorn', 31),
 ('Carol', 'Corn', 32),
 ('Dave', 'Durian', 33),
 ('Eve', 'Elderberry', 34),
 ('Mallory', 'Melon', 15)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
header: tuple[str, str, str]
rows: list[tuple[str, str, str]]

# endregion

# Treść zadania
# 1. Użyj wyrażenia z gwiazdką do odseparowania nagłówka od wierszy
# 2. Zdefiniuj zmienną `header` z nagłówkiem (pierwszy wiersz)
# 3. Zdefiniuj zmienną `rows` z pozostałymi wierszami
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    ('firstname', 'lastname', 'age'),
    ('Alice', 'Apricot', 30),
    ('Bob', 'Blackthorn', 31),
    ('Carol', 'Corn', 32),
    ('Dave', 'Durian', 33),
    ('Eve', 'Elderberry', 34),
    ('Mallory', 'Melon', 15),
]

# Oczekiwany wynik
# >>> header
# ('firstname', 'lastname', 'age')
#
# >>> rows
# [('Alice', 'Apricot', 30),
#  ('Bob', 'Blackthorn', 31),
#  ('Carol', 'Corn', 32),
#  ('Dave', 'Durian', 33),
#  ('Eve', 'Elderberry', 34),
#  ('Mallory', 'Melon', 15)]

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
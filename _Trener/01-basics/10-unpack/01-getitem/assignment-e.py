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

>>> assert header is not Ellipsis, \
'Variable `header` has an invalid value; assign result of your program to it.'

>>> assert type(header) is tuple, \
'Variable `header` has an invalid type; expected: `tuple`.'

>>> assert header not in rows, \
'Header should not be in `rows`'

>>> assert rows is not Ellipsis, \
'Variable `rows` has an invalid value; assign result of your program to it.'

>>> assert all(type(x) is tuple for x in rows), \
'Variable `rows` has elements of an invalid type; all items should be: `tuple`.'

>>> content = open(__file__).read()
>>> assert 'DATA'+'[1:]' not in content, \
'Slice `list[start:stop:step]` was used; expected: use getitem `list[index]`.'

>>> assert 'DATA'+'[1:11]' not in content, \
'Slice `list[start:stop:step]` was used; expected: use getitem `list[index]`.'

>>> pprint(header)
('firstname', 'lastname', 'age')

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
header = tuple[str,str,str]
rows = list[tuple[str,str,int]]

# endregion

# Treść zadania
# 1. Zdefiniuj `header: tuple[str]` z nagłówkiem (pierwsza linia `DATA`)
# 2. Zdefiniuj `rows: list[tuple]` z wierszami (wszystkie inne linie `DATA`)
# 3. Użyj getitem, tj. `list[index]`
# 4. Nie używaj slice, tj. `list[start:stop:step]`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `list.append()`
# endregion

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
header = ...
rows = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert len(result) > 0, \
'Variable `result` has an invalid length; expected more than zero elements.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is tuple for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `tuple`.'

>>> from pprint import pprint
>>> pprint(result, width=30)
[('Alice', 'Apricot'),
 ('Bob', 'Blackthorn'),
 ('Carol', 'Corn'),
 ('Dave', 'Durian'),
 ('Eve', 'Elderberry')]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[tuple[str,str]]

# endregion

# Treść zadania
# 1. Zdefiniuj `result: list[tuple]` z imionami i nazwiskami użytkowników,
#    jeżeli wiek użytkownika jest 18 lub więcej
#    przykład: [('Alice', 'Apricot'), ('Bob', 'Blackthorn'), ...]
# 2. Pomiń nagłówek: ('firstname', 'lastname')
# 3. Użyj assignment expression w list comprehension
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `str.splitlines()`
# - `str.split()`
# endregion

# Dane wejściowe
DATA = """firstname,lastname,age
Alice,Apricot,30
Bob,Blackthorn,31
Carol,Corn,32
Dave,Durian,33
Eve,Elderberry,34
Mallory,Melon,15
"""

header, *lines = DATA.splitlines()

# Oczekiwany wynik
# >>> result
# [('Alice', 'Apricot'),
#  ('Bob', 'Blackthorn'),
#  ('Carol', 'Corn'),
#  ('Dave', 'Durian'),
#  ('Eve', 'Elderberry')]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
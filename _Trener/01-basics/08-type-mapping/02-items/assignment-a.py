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

>>> assert type(result1) is list, \
'Variable `result1` has an invalid type; expected: `list`.'

>>> assert all(type(x) is str for x in result1), \
'Variable `result1` has elements of an invalid type; all items should be: `str`.'

>>> assert type(result2) is list, \
'Variable `result2` has an invalid type; expected: `list`.'

>>> assert all(type(x) in (str,int) for x in result2), \
'All elements in `result2` should be str or int'

>>> assert type(result3) is list, \
'Variable `result3` has an invalid type; expected: `list`.'

>>> assert all(type(x) is tuple for x in result3), \
'Variable `result3` has elements of an invalid type; all items should be: `tuple`.'

>>> pprint(result1)
['firstname', 'lastname', 'age']

>>> pprint(result2)
['Alice', 'Apricot', 30]

>>> pprint(result3, width=40)
[('firstname', 'Alice'),
 ('lastname', 'Apricot'),
 ('age', 30)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: list[str]
result2: list[str|int]
result3: list[tuple[str,str|int]]

# endregion

# Treść zadania
# 1. Użyj `DATA: dict`
# 2. Zdefiniuj zmienne:
#    - `result1: list[str]` z kluczami z `DATA`
#    - `result2: list[str]` z wartościami z `DATA`
#    - `result3: list[tuple]` z elementami z `DATA`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `list()`
# - `dict.keys()`
# endregion

# Dane wejściowe
DATA = {
    'firstname': 'Alice',
    'lastname': 'Apricot',
    'age': 30,
}

# Oczekiwany wynik
# >>> result1
# ['firstname', 'lastname', 'age']
#
# >>> result2
# ['Alice', 'Apricot', 30]
#
# >>> result3
# [('firstname', 'Alice'),
#  ('lastname', 'Apricot'),
#  ('age', 30)]

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert len(result) > 0, \
'Variable `result` has an invalid length; expected more than zero elements.'

>>> assert all(type(x) is str for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `str`.'

>>> result = sorted(result)
>>> pprint(result)
['alice@example.com',
 'bob@example.com',
 'carol@example.com',
 'mallory@example.net']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[str]

# endregion

# Treść zadania
# 1. Zdefiniuj `result: list` z adresami email z `DATA`,
#    mającymi domenę wymienioną w `DOMAINS`
# 2. Nazwa domeny to część adresu email po znaku `@`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    {'name': 'Alice', 'email': 'alice@example.com'},
    {'name': 'Bob', 'email': 'bob@example.com'},
    {'name': 'Carol', 'email': 'carol@example.com'},
    {'name': 'Dave', 'email': 'dave@example.org'},
    {'name': 'Eve', 'email': 'eve@example.org'},
    {'name': 'Mallory', 'email': 'mallory@example.net'},
]

DOMAINS = ('example.com', 'example.net')

# Oczekiwany wynik
# >>> result
# ['alice@example.com',
#  'bob@example.com',
#  'carol@example.com',
#  'mallory@example.net']

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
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
>>> import string

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> pprint(result, width=40, sort_dicts=True)
{'alice': 'Alice Apricot',
 'bob': 'Bob Blackthorn',
 'carol': 'Carol Corn',
 'dave': 'Dave Durian',
 'eve': 'Eve Elderberry',
 'mallory': 'Mallory Melon'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, str]

# endregion

# Treść zadania
# 1. Użyj `DATA1: dict`
# 2. Użyj `DATA2: dict`
# 3. Zdefiniuj `result: dict` z unią `DATA1` i `DATA2`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `|` - "or" operator
# endregion

# Dane wejściowe
DATA1 = {
    'alice': 'Alice Apricot',
    'bob': 'Bob Blackthorn',
    'carol': 'Carol Corn',
}

DATA2 = {
    'dave': 'Dave Durian',
    'eve': 'Eve Elderberry',
    'mallory': 'Mallory Melon',
}

# Oczekiwany wynik
# >>> result
# {'alice': 'Alice Apricot',
#  'bob': 'Bob Blackthorn',
#  'carol': 'Carol Corn',
#  'dave': 'Dave Durian',
#  'eve': 'Eve Elderberry',
#  'mallory': 'Mallory Melon'}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
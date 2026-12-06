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

>>> type(result)
<class 'dict'>

>>> pprint(result, sort_dicts=False)
{'Doctorate': 6,
 'Prof-school': 6,
 'Masters': 5,
 'Bachelor': 5,
 'Engineer': 5,
 'HS-grad': 4,
 'Junior High': 3,
 'Primary School': 2,
 'Kindergarten': 1}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str,int]

# endregion

# Treść zadania
# 1. Przekonwertuj do `result: dict[str,int]`
# 2. Użyj zagnieżdżonego rozwinięcia słownikowego
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - nested `for`
# - `dict.items()`
# - `str()`
# endregion

# Dane wejściowe
DATA = {
    6: ['Doctorate', 'Prof-school'],
    5: ['Masters', 'Bachelor', 'Engineer'],
    4: ['HS-grad'],
    3: ['Junior High'],
    2: ['Primary School'],
    1: ['Kindergarten'],
}

# Oczekiwany wynik
# >>> result
# {'Doctorate': 6,
#  'Prof-school': 6,
#  'Masters': 5,
#  'Bachelor': 5,
#  'Engineer': 5,
#  'HS-grad': 4,
#  'Junior High': 3,
#  'Primary School': 2,
#  'Kindergarten': 1}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert type(result) is permutations, \
'Variable `result` has an invalid type; expected: `permutations`.'

>>> result = list(result)

>>> from pprint import pprint
>>> pprint(result, width=72, sort_dicts=False)
[('login', 'edit_profile', 'logout'),
 ('login', 'logout', 'edit_profile'),
 ('edit_profile', 'login', 'logout'),
 ('edit_profile', 'logout', 'login'),
 ('logout', 'login', 'edit_profile'),
 ('logout', 'edit_profile', 'login')]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: permutations

# endregion

# Importy
from itertools import permutations

# Treść zadania
# 1. Zdefiniuj zmienną `result` z wygenerowanymi danymi testowymi
# 2. Użyj funkcji `itertools.permutations()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
ACTIONS = ['login', 'edit_profile', 'logout']

# Oczekiwany wynik
# >>> result
# [('login', 'edit_profile', 'logout'),
#  ('login', 'logout', 'edit_profile'),
#  ('edit_profile', 'login', 'logout'),
#  ('edit_profile', 'logout', 'login'),
#  ('logout', 'login', 'edit_profile'),
#  ('logout', 'edit_profile', 'login')]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
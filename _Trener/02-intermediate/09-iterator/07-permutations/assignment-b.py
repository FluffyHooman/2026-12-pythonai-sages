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
[('play', 'stop', 'next', 'previous'),
 ('play', 'stop', 'previous', 'next'),
 ('play', 'next', 'stop', 'previous'),
 ('play', 'next', 'previous', 'stop'),
 ('play', 'previous', 'stop', 'next'),
 ('play', 'previous', 'next', 'stop'),
 ('stop', 'play', 'next', 'previous'),
 ('stop', 'play', 'previous', 'next'),
 ('stop', 'next', 'play', 'previous'),
 ('stop', 'next', 'previous', 'play'),
 ('stop', 'previous', 'play', 'next'),
 ('stop', 'previous', 'next', 'play'),
 ('next', 'play', 'stop', 'previous'),
 ('next', 'play', 'previous', 'stop'),
 ('next', 'stop', 'play', 'previous'),
 ('next', 'stop', 'previous', 'play'),
 ('next', 'previous', 'play', 'stop'),
 ('next', 'previous', 'stop', 'play'),
 ('previous', 'play', 'stop', 'next'),
 ('previous', 'play', 'next', 'stop'),
 ('previous', 'stop', 'play', 'next'),
 ('previous', 'stop', 'next', 'play'),
 ('previous', 'next', 'play', 'stop'),
 ('previous', 'next', 'stop', 'play')]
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
BUTTONS = ['play', 'stop', 'next', 'previous']

# Oczekiwany wynik
# >>> result
# [('play', 'stop', 'next', 'previous'),
#  ('play', 'stop', 'previous', 'next'),
#  ('play', 'next', 'stop', 'previous'),
#  ...
#  ('previous', 'next', 'play', 'stop'),
#  ('previous', 'next', 'stop', 'play')]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
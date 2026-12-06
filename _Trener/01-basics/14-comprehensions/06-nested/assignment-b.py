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
<class 'list'>

>>> pprint(result, width=15, sort_dicts=False)
[[1, 0, 0],
 [0, 1, 0],
 [0, 0, 1]]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[list[int]]

# endregion

# Treść zadania
# 1. Wygeneruj macierz tożsamościową 3x3,
#    (wypełnioną zerami, jedynki na przekątnej z górny-lewy róg do dolny-prawy)
# 2. Użyj zagnieżdżonego rozwinięcia
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `range(3)`
# - `[x for x in ...]`
# endregion

# Oczekiwany wynik
# >>> result
# [[1, 0, 0],
#  [0, 1, 0],
#  [0, 0, 1]]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
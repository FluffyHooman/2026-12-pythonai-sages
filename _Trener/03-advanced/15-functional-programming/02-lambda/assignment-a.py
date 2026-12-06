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

>>> type(result) is float
True
>>> result
245.0
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: float

# endregion

# Treść zadania
# 1. Zastąp funkcje `odd()` i `cube()` wyrażeniami `lambda`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `mean = sum(...) / len(...)`
# - type cast to `list()` before calculating mean to expand generator
# endregion

# Dane wejściowe
def odd(x):
    return x % 2

def cube(x):
    return x ** 3

# Oczekiwany wynik
# >>> result
# 245.0

# Twoje rozwiązanie
numbers = range(0,10)
filtered = filter(odd, numbers)
mapped = map(cube, filtered)
tupled = tuple(mapped)
result = sum(tupled) / len(tupled)

# Run Doctests
run_doctests(verbose=True)
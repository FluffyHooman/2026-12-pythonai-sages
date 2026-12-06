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

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert all(type(x) is int for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `int`.'

>>> result
{0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[int,int]

# endregion

# Treść zadania
# 1. Zdefiniuj zmienną `result: dict` z:
#    - `klucz: int` liczba całkowita od 0 (włącznie) do 5 (rozłącznie)
#    - `wartość: int` wartość dla klucza podniesiona do kwadratu
# 2. Non-functional requirements:
#    - Użyj dict comprehension
#    - Użyj funkcji `range()`
#    - Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `[... for ... in ...]`
# - `range(start,stop)`
# - `start is inclusive`
# - `stop is exclusive`
# endregion

# Oczekiwany wynik
# >>> result
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
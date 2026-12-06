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

>>> result is not Ellipsis
True
>>> type(result) in (set, list, tuple, frozenset)
True
>>> sorted(result)
['age', 'firstname', 'lastname']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: set[str] | list[str]

# endregion

# Treść zadania
# 1. Zbierz unikalne klucze z wszystkich wierszy w jednej sekwencji `result`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `row.keys()`
# - Compare solutions with `Micro-benchmarking`
# endregion

# Dane wejściowe
DATA = [
    {'firstname': 'Alice', 'lastname': 'Apricot'},
    {'firstname': 'Bob', 'age': 31},
    {'lastname': 'Corn', 'firstname': 'Carol'},
    {'lastname': 'Durian', 'age': 33},
    {'age': 34, 'firstname': 'Eve'},
    {'age': 15, 'lastname': 'Mallory', },
]

# Oczekiwany wynik
# >>> result
# ['age', 'firstname', 'lastname']

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is dict for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `dict`.'

>>> result  # doctest: +NORMALIZE_WHITESPACE
[{'species': 'virginica', 'mean': 3.875},
 {'species': 'setosa', 'mean': 2.65},
 {'species': 'versicolor', 'mean': 3.475},
 {'species': 'virginica', 'mean': 6.0},
 {'species': 'versicolor', 'mean': 3.95},
 {'species': 'setosa', 'mean': 4.7}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[dict]

# endregion

# Treść zadania
# 1. Zdefiniuj `result: list[dict]`
# 2. Iteruj po `DATA` separując `values` od `species`
# 3. Do `result` dodawaj dict z:
#    - klucz: `species`, wartość: nazwa gatunku
#    - klucz: `mean`, wartość: wynik średniej arytmetycznej `values`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    ('sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species'),
    (5.8, 2.7, 5.1, 1.9, 'virginica'),
    (5.1, 0.2, 'setosa'),
    (5.7, 2.8, 4.1, 1.3, 'versicolor'),
    (6.3, 5.7, 'virginica'),
    (6.4, 1.5, 'versicolor'),
    (4.7, 'setosa'),
]

def mean(*args):
    return sum(args) / len(args)

# Oczekiwany wynik
# [{'species': 'virginica', 'mean': 3.875},
#  {'species': 'setosa', 'mean': 2.65},
#  {'species': 'versicolor', 'mean': 3.475},
#  {'species': 'virginica', 'mean': 6.0},
#  {'species': 'versicolor', 'mean': 3.95},
#  {'species': 'setosa', 'mean': 4.7}]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
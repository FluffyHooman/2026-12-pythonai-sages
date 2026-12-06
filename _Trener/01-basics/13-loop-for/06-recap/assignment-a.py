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

>>> assert type(values) is list
>>> assert type(species) is list
>>> assert all(type(x) is tuple for x in values)
>>> assert all(type(x) is str for x in species)

>>> pprint(values)
[(5.8, 2.7, 5.1, 1.9),
 (5.1, 3.5, 1.4, 0.2),
 (5.7, 2.8, 4.1, 1.3),
 (6.3, 2.9, 5.6, 1.8),
 (6.4, 3.2, 4.5, 1.5),
 (4.7, 3.2, 1.3, 0.2)]

>>> pprint(species)
['virginica', 'setosa', 'versicolor', 'virginica', 'versicolor', 'setosa']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
values: list[tuple[float, float, float, float]]
species: list[str]

# endregion

# Treść zadania
# 1. Rozdziel wartości numeryczne od nazw gatunków
# 2. Wynik przypisz do zmiennych:
#    - `values: list[tuple]` - lista wartości numerycznych (np. 5.8, 2.7, 5.1)
#    - `species: list[str]` - nazwy gatunków (np. 'virginica', 'setosa', ...)
# 3. Zwróć uwagę, że pierwszy wiersz w `DATA` to nagłówek i trzeba go pominąć
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    ('sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species'),
    (5.8, 2.7, 5.1, 1.9, 'virginica'),
    (5.1, 3.5, 1.4, 0.2, 'setosa'),
    (5.7, 2.8, 4.1, 1.3, 'versicolor'),
    (6.3, 2.9, 5.6, 1.8, 'virginica'),
    (6.4, 3.2, 4.5, 1.5, 'versicolor'),
    (4.7, 3.2, 1.3, 0.2, 'setosa'),
]

header = DATA[0]
rows = DATA[1:]

# Oczekiwany wynik
# >>> values
# [(5.8, 2.7, 5.1, 1.9),
#  (5.1, 3.5, 1.4, 0.2),
#  (5.7, 2.8, 4.1, 1.3),
#  (6.3, 2.9, 5.6, 1.8),
#  (6.4, 3.2, 4.5, 1.5),
#  (4.7, 3.2, 1.3, 0.2)]
#
# >>> species
# ['virginica', 'setosa', 'versicolor', 'virginica', 'versicolor', 'setosa']

# Twoje rozwiązanie
values = ...
species = ...

# Run Doctests
run_doctests(verbose=True)
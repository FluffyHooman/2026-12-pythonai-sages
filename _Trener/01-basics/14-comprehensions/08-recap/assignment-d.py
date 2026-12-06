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

>>> assert type(features_train) is list, \
'Variable `features_train` has an invalid type; expected: `list`.'

>>> assert type(features_test) is list, \
'Variable `features_test` has an invalid type; expected: `list`.'

>>> assert type(labels_train) is list, \
'Variable `labels_train` has an invalid type; expected: `list`.'

>>> assert type(labels_test) is list, \
'Variable `labels_test` has an invalid type; expected: `list`.'

>>> assert all(type(x) is tuple for x in features_train), \
'Variable `features_train` has elements of an invalid type; all items should be: `tuple`.'

>>> assert all(type(x) is tuple for x in features_test), \
'Variable `features_test` has elements of an invalid type; all items should be: `tuple`.'

>>> assert all(type(x) is str for x in labels_train), \
'Variable `labels_train` has elements of an invalid type; all items should be: `str`.'

>>> assert all(type(x) is str for x in labels_test), \
'Variable `labels_test` has elements of an invalid type; all items should be: `str`.'

>>> pprint(features_train)
[(5.8, 2.7, 5.1, 1.9),
 (5.1, 3.5, 1.4, 0.2),
 (5.7, 2.8, 4.1, 1.3),
 (6.3, 2.9, 5.6, 1.8),
 (6.4, 3.2, 4.5, 1.5),
 (4.7, 3.2, 1.3, 0.2)]

>>> pprint(features_test)
[(7.0, 3.2, 4.7, 1.4),
 (7.6, 3.0, 6.6, 2.1),
 (4.9, 3.0, 1.4, 0.2),
 (4.9, 2.5, 4.5, 1.7)]

>>> pprint(labels_train)
['virginica', 'setosa', 'versicolor', 'virginica', 'versicolor', 'setosa']

>>> pprint(labels_test)
['versicolor', 'virginica', 'setosa', 'virginica']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
features_train: list[tuple]
features_test: list[tuple]
labels_train: list[str]
labels_test: list[str]

# endregion

# Treść zadania
# 1. Używając List Comprehension podziel `DATA` na:
#    - `features_train: list[tuple]` - 60% pierwszych features w `DATA`
#    - `features_test: list[tuple]` - 40% ostatnich features w `DATA`
#    - `labels_train: list[str]` - 60% pierwszych labels w `DATA`
#    - `labels_test: list[str]` - 40% ostatnich labels w `DATA`
# 2. Aby to zrobić, wylicz punkt podziału:
#    - długość `DATA` razy zadany procent (60% = 0.6)
#    - pamiętaj, że indeksy slice muszą być `int` a nie `float`
#    - na przykład: if zbiór danych ma 10 wierszy, to 6 wierszy będzie
#      do treningu, a 4 do testów
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `iterable[:split]`
# - `iterable[split:]`
# endregion

# Dane wejściowe
DATA = [
    ('sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species'),
    (5.8, 2.7, 5.1, 1.9, 'virginica'),
    (5.1, 3.5, 1.4, 0.2, 'setosa'),
    (5.7, 2.8, 4.1, 1.3, 'versicolor'),
    (6.3, 2.9, 5.6, 1.8, 'virginica'),
    (6.4, 3.2, 4.5, 1.5, 'versicolor'),
    (4.7, 3.2, 1.3, 0.2, 'setosa'),
    (7.0, 3.2, 4.7, 1.4, 'versicolor'),
    (7.6, 3.0, 6.6, 2.1, 'virginica'),
    (4.9, 3.0, 1.4, 0.2, 'setosa'),
    (4.9, 2.5, 4.5, 1.7, 'virginica'),
]

ratio = 0.6
header = DATA[0]
rows = DATA[1:]
split = int(len(rows) * ratio)

# Oczekiwany wynik
# >>> features_train
# [(5.8, 2.7, 5.1, 1.9),
#  (5.1, 3.5, 1.4, 0.2),
#  (5.7, 2.8, 4.1, 1.3),
#  (6.3, 2.9, 5.6, 1.8),
#  (6.4, 3.2, 4.5, 1.5),
#  (4.7, 3.2, 1.3, 0.2)]
#
# >>> features_test
# [(7.0, 3.2, 4.7, 1.4),
#  (7.6, 3.0, 6.6, 2.1),
#  (4.9, 3.0, 1.4, 0.2),
#  (4.9, 2.5, 4.5, 1.7)]
#
# >>> labels_train
# ['virginica', 'setosa', 'versicolor', 'virginica', 'versicolor', 'setosa']
#
# >>> labels_test
# ['versicolor', 'virginica', 'setosa', 'virginica']

# Twoje rozwiązanie
features_train = ...
features_test = ...
labels_train = ...
labels_test = ...

# Run Doctests
run_doctests(verbose=True)
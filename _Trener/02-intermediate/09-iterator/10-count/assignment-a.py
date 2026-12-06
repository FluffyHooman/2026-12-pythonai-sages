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

>>> from inspect import isfunction, isgeneratorfunction

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert len(result) > 0, \
'Variable `result` has an invalid length; expected more than zero elements.'

>>> assert all(type(x) is str for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `str`.'

>>> result
{'virginica': 0, 'setosa': 1, 'versicolor': 2}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, int]

# endregion

# Importy
from itertools import count

# Treść zadania
# 1. Algorytm `label_encoder` koduje etykiety (str) do liczb (int).
#    Kolejnym wystąpieniom unikalnych etykiet przyporządkowuje liczby.
#    przykład: {'virginica': 0, 'setosa': 1, 'versicolor': 2}
# 2. Zmodyfikuj kod poniżej i użyj `itertools.count()` zamiast `i`
# 3. Wynik funkcji ma być `dict[str,int]`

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

# Oczekiwany wynik
# >>> result
# {'virginica': 0, 'setosa': 1, 'versicolor': 2}

# Twoje rozwiązanie
result = {}
i = 0

for *_, species in DATA[1:]:
    if species not in result:
        result[species] = i
        i += 1

# Run Doctests
run_doctests(verbose=True)
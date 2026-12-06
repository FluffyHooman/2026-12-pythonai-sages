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
>>> result = list(result)
>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is dict for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `dict`.'

>>> from pprint import pprint
>>> pprint(result)
[{'petal_length': 5.1,
  'petal_width': 1.9,
  'sepal_length': 5.8,
  'sepal_width': 2.7,
  'species': 'virginica'},
 {'petal_length': 1.4,
  'petal_width': 0.2,
  'sepal_length': 5.1,
  'sepal_width': 3.5,
  'species': 'setosa'},
 {'petal_length': 4.1,
  'petal_width': 1.3,
  'sepal_length': 5.7,
  'sepal_width': 2.8,
  'species': 'versicolor'}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[dict]

# endregion

# Treść zadania
# 1. Wygeneruj `header: list[str]` z pierwszej linii `DATA`
# 2. Przekonwertuj `DATA` to `result: list[dict]`
# 3. Użyj nagłówka jako kluczy
# 4. Przekonwertuj wartości numeryczne do `float`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `str.split()`
# - `list() + list()`
# - `list.append()`
# - `tuple()`
# endregion

# Dane wejściowe
DATA = """sepal_length,sepal_width,petal_length,petal_width,species
5.8,2.7,5.1,1.9,virginica
5.1,3.5,1.4,0.2,setosa
5.7,2.8,4.1,1.3,versicolor"""

# Oczekiwany wynik
# >>> result
# [{'petal_length': 5.1,
#   'petal_width': 1.9,
#   'sepal_length': 5.8,
#   'sepal_width': 2.7,
#   'species': 'virginica'},
#  {'petal_length': 1.4,
#   'petal_width': 0.2,
#   'sepal_length': 5.1,
#   'sepal_width': 3.5,
#   'species': 'setosa'},
#  {'petal_length': 4.1,
#   'petal_width': 1.3,
#   'sepal_length': 5.7,
#   'sepal_width': 2.8,
#   'species': 'versicolor'}]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
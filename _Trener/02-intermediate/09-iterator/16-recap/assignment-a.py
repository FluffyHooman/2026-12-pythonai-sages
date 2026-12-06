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

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert all(type(x) is int for x in result.keys()), \
'Variable `result.keys()` has elements of an invalid type; all items should be: `int`.'

>>> assert all(type(x) is str for x in result.values()), \
'Variable `result.values()` has elements of an invalid type; all items should be: `str`.'

>>> from pprint import pprint
>>> pprint(result, width=30, sort_dicts=False)
{0: 'setosa',
 1: 'virginica',
 2: 'versicolor'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[int,str]

# endregion

# Treść zadania
# 1. Z `DATA` odseparuj nagłówek (pierwsza linia) od pozostałych linii
# 2. Rozdziel nagłówek po przecinku `,` na:
#    - `nrows` - liczba wierszy
#    - `nvalues` - liczba wartości
#    - `class_labels` - nazwy gatunków
# 3. Wygeneruj `result: dict[int,str]` z `class_labels`:
#    - 0: setosa
#    - 1: virginica
#    - 2: versicolor
# 4. Użyj `enumerate()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict()`
# - `enumerate()`
# - `str.splitlines()`
# - `str.strip()`
# - `str.split()`
# - line: "3,4,setosa,virginica,versicolor" is not an error
# - 3 - rows
# - 4 - number of features (values)
# - setosa,virginica,versicolor - if 0 then setosa, if 1 then virginica, etc.
# endregion

# Dane wejściowe
DATA = """3,4,setosa,virginica,versicolor
5.8,2.7,5.1,1.9,1
5.1,3.5,1.4,0.2,0
5.7,2.8,4.1,1.3,2"""

# Oczekiwany wynik
# >>> header
# '3,4,setosa,virginica,versicolor'
#
# >>> lines
# ['5.8,2.7,5.1,1.9,1', '5.1,3.5,1.4,0.2,0', '5.7,2.8,4.1,1.3,2']
#
# >>> nrows
# '3'
#
# >>> nvalues
# '4'
#
# >>> class_labels
# ['setosa', 'virginica', 'versicolor']
#
# >>> result
# {0: 'setosa', 1: 'virginica', 2: 'versicolor'}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
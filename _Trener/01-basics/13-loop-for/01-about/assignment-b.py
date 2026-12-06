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

>>> assert all(type(x) is int for x in result.values()), \
'Variable `result.values()` has elements of an invalid type; all items should be: `int`.'

>>> assert 'red' in result.keys()
>>> assert 'green' in result.keys()
>>> assert 'blue' in result.keys()

>>> result
{'red': 3, 'green': 2, 'blue': 2}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str,int]

# endregion

# Treść zadania
# 1. Zlicz wystąpienia każdego z kolorów w `DATA`
# 2. Zdefiniuj `result: dict`:
#    - klucz: nazwa koloru (str)
#    - wartość: liczba wystąpień (int)
# 3. Użyj pętli `for` do iterowania po `DATA`
# 4. Nie używaj `list.count()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - Check if `color` is already in `result`
# - If does not exist, then add it to `result` with value 1
# - If exists, then increment the value by 1
# endregion

# Dane wejściowe
DATA = ['red', 'green', 'blue', 'red', 'green', 'red', 'blue']

# Oczekiwany wynik
# >>> result
# {'red': 3, 'green': 2, 'blue': 2}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
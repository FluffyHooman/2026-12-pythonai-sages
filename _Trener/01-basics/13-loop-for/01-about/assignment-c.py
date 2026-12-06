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

>>> assert all(type(x) is str for x in result.keys())
>>> assert all(type(x) is int for x in result.values())

>>> result
{'small': 16, 'medium': 19, 'large': 15}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str,int]

# endregion

# Treść zadania
# 1. Zlicz liczby w przedziałach (dolny włącznie, górny rozłącznie)
# 2. Zdefiniuj `small: int` - liczba wystąpień liczb pomiędzy 0 i 3
# 3. Zdefiniuj `medium: int` - liczba wystąpień liczb pomiędzy 3 i 7
# 4. Zdefiniuj `large: int` - liczba wystąpień liczb pomiędzy 7 i 10
# 5. Użyj pętli `for` do iterowania po `DATA`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    1, 4, 6, 7, 4, 4, 4, 5, 1, 7, 0,
    0, 6, 5, 0, 0, 9, 7, 0, 4, 4, 8,
    2, 4, 0, 0, 1, 9, 1, 7, 8, 8, 9,
    1, 3, 5, 6, 8, 2, 8, 1, 3, 9, 5,
    4, 8, 1, 9, 6, 3,
]

# Oczekiwany wynik
# >>> result
# {'small': 16, 'medium': 19, 'large': 15}

# Twoje rozwiązanie
result = {'small': 0, 'medium': 0, 'large': 0}

# Run Doctests
run_doctests(verbose=True)
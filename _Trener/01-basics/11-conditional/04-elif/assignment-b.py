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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert all(type(x) is str for x in result.keys()), \
'Variable `result.keys()` has elements of an invalid type; all items should be: `str`.'

>>> assert all(type(x) is int for x in result.values()), \
'Variable `result.values()` has elements of an invalid type; all items should be: `int`.'

>>> result
{'small': 0, 'medium': 1, 'large': 0}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str,int]

# endregion

# Treść zadania
# 1. Jeżeli zmienna `NUMBER` jest w zakresie:
#    - od 0 (włącznie) do 3 (rozłącznie) - wtedy zwiększ zmienną `result['small']` o 1
#    - od 3 (włącznie) do 7 (rozłącznie) - wtedy zwiększ zmienną `result['medium']` o 1
#    - od 7 (włącznie) do 10 (rozłącznie) - wtedy zwiększ zmienną `result['large']` o 1
# 2. Użyj bloków `elif`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
NUMBER = 5

result = {
    'small': 0,
    'medium': 0,
    'large': 0,
}

# Oczekiwany wynik
# >>> result
# {'small': 0, 'medium': 1, 'large': 0}

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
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

>>> from inspect import isfunction

>>> assert isfunction(even), \
'Object `even` must be a function'

>>> assert isfunction(square), \
'Object `square` must be a function'

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is int, \
'Variable `result` has an invalid type; expected: `int`.'

>>> result
147456
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: int

# endregion

# Importy
from functools import reduce

# Treść zadania
# 1. Zdefiniuj `result` jako `range()` od 1 (włącznie) do 10 (rozłącznie)
# 2. Przemapuj `result` używając funkcji `square`
# 3. Przefiltruj `result` używając funkcji `even`
# 4. Zredukuj `result` używając funkcji `product`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `range()`
# - `map()`
# - `filter()`
# - `reduce()`
# endregion

# Dane wejściowe
def even(x):
    return x % 2 == 0

def square(x):
    return x ** 2

def product(x, y):
    return x * y

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
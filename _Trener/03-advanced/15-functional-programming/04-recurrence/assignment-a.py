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

>>> factorial(1)
1

>>> factorial(2)
2

>>> factorial(5)
120

>>> factorial(9)
362880

>>> factorial(10)
3628800

>>> [factorial(x) for x in range(10)]
[1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
factorial: Callable[[int], int]

# endregion

# Treść zadania
# 1. Silnia to iloczyn liczby i wszystkich liczb mniejszych od niej, np:
#    1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800, ...
# 2. Zdefiniuj funkcję `factorial(n)` używającą rekurencji do obliczania silni liczby
# 3. Dla `n` równej 0, zwróć 1
# 4. W przeciwnym wypadku zwróć iloczyn `n * factorial(n-1)`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> factorial(1)
# 1
#
# >>> factorial(2)
# 2
#
# >>> factorial(5)
# 120
#
# >>> factorial(9)
# 362880
#
# >>> factorial(10)
# 3628800
#
# >>> [factorial(x) for x in range(10)]
# [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]

# Twoje rozwiązanie
def factorial():
    ...

# Run Doctests
run_doctests(verbose=True)
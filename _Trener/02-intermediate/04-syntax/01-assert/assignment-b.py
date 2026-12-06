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

>>> add_numbers(1, 0)
1
>>> add_numbers(0, 1)
1
>>> add_numbers(1.0, 0)
1.0
>>> add_numbers(0, 1.0)
1.0
>>> add_numbers('1', 0)
Traceback (most recent call last):
AssertionError: Parameter `a` must be int or float
>>> add_numbers(0, '1')
Traceback (most recent call last):
AssertionError: Parameter `b` must be int or float
>>> add_numbers([1], 0)
Traceback (most recent call last):
AssertionError: Parameter `a` must be int or float
>>> add_numbers(0, [1])
Traceback (most recent call last):
AssertionError: Parameter `b` must be int or float
>>> add_numbers(True, 0)
Traceback (most recent call last):
AssertionError: Parameter `a` must be int or float
>>> add_numbers(0, False)
Traceback (most recent call last):
AssertionError: Parameter `b` must be int or float
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
add_numbers: Callable[[int, int], int]

# endregion

# Treść zadania
# 1. Sprawdź poprawność wartości przekazanej do funkcji `add_numbers`:
#    - zapewnij, że typ `a` oraz `b` jest int lub float
#    - jeżeli nie, podnieś błąd asercji z komunikatem:
#      'Parameter `a` must be int or float'
# 2. Wymagania niefunkcjonalne:
#    - Rozwiązanie zapisz wewnątrz funkcji `add_numbers`
#    - Zwróć uwagę na poziom wcięć
#    - Użyj słowa kluczowego `assert`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `assert`
# - `isinstance()`
# - `type()`
# endregion

# Twoje rozwiązanie
def add_numbers(a, b):
    return a + b

# Run Doctests
run_doctests(verbose=True)
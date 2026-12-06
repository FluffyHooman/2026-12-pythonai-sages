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

>>> check({1, 2, 3})
>>> check({1, 3, 2})
>>> check({2, 1, 3})
>>> check({2, 3, 1})
>>> check({3, 1, 2})
>>> check({3, 2, 1})
>>> check({1, 2})
Traceback (most recent call last):
AssertionError
>>> check({1, 3})
Traceback (most recent call last):
AssertionError
>>> check({2, 1})
Traceback (most recent call last):
AssertionError
>>> check({2, 3})
Traceback (most recent call last):
AssertionError
>>> check({3, 1})
Traceback (most recent call last):
AssertionError
>>> check({3, 2})
Traceback (most recent call last):
AssertionError
>>> check({1})
Traceback (most recent call last):
AssertionError
>>> check({2})
Traceback (most recent call last):
AssertionError
>>> check({3})
Traceback (most recent call last):
AssertionError
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
check: Callable[[set[int]], None]

# endregion

# Treść zadania
# 1. Sprawdź poprawność wartości przekazanej do funkcji `check`:
#    - zapewnij, że `data: set` ma liczby: 1, 2 i 3
#    - jeżeli nie, podnieś błąd asercji
# 2. Wymagania niefunkcjonalne:
#    - Rozwiązanie zapisz wewnątrz funkcji `check`
#    - Zwróć uwagę na poziom wcięć
#    - Użyj słowa kluczowego `assert`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `assert`
# endregion

# Twoje rozwiązanie
def check(data):
    ...

# Run Doctests
run_doctests(verbose=True)
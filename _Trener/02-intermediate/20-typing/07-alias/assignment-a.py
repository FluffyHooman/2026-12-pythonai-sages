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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> from typing import get_type_hints
>>> get_type_hints(add)
{'a': Number, 'b': Number, 'return': Number}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
add: Callable[[int|float, int|float], int|float]

# endregion

# Treść zadania
# 1. Zdefiniuj typ `Number` do anotacji zmiennych
# 2. Użyj słowa kluczowego `type` oraz notacji unii
# 3. Zmodyfikuj sygnaturę funkcji używając typu `Number`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# type Number = ...
#
# def add(a: Number, b: Number) -> Number:
#     return a + b

# Twoje rozwiązanie
def add(a: int | float, b: int | float) -> int | float:
    return a + b

# Run Doctests
run_doctests(verbose=True)
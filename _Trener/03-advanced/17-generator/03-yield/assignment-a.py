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

>>> from inspect import isfunction, isgenerator, isgeneratorfunction

>>> assert isfunction(a)
>>> assert isfunction(b)

>>> assert not isgeneratorfunction(a)
>>> assert isgeneratorfunction(b)

>>> assert not isgenerator(a([]))
>>> assert isgenerator(b([]))

>>> list(a(DATA))
[1, 4, 9, 16, 25]

>>> list(b(DATA))
[1, 4, 9, 16, 25]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
a: Callable[[list[int]], list[int]]
b: Callable[[list[int]], Generator[list[int], None, None]]

# endregion

# Treść zadania
# 1. Stwórz zwykłą funkcję `a(data: list)`, która zwraca listę kwadratów liczb w `data`
# 2. Stwórz funkcję generatora `b(data: list)`, która jelduje kwadraty liczb w `data`
# 3. Nie używaj składni list comprehension i generator expressions
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [1, 2, 3, 4, 5]

# Oczekiwany wynik
# >>> DATA = [1, 2, 3, 4, 5]
#
# >>> list(a(DATA))
# [1, 4, 9, 16, 25]
#
# >>> list(b(DATA))
# [1, 4, 9, 16, 25]

# Twoje rozwiązanie
def a(data):
    ...

def b(data):
    ...

# Run Doctests
run_doctests(verbose=True)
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

>>> mean(1)
1.0
>>> mean(1, 2)
1.5
>>> mean(1, 2, 3)
2.0
>>> mean(1, 2, 3, 4)
2.5
>>> mean()
Traceback (most recent call last):
ValueError: Invalid argument
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
mean: Callable[[tuple[int|float]], float | int]

# endregion

# Treść zadania
# 1. Napisz funkcję `mean()`, wyliczającą średnią arytmetyczną
# 2. Funkcja przyjmuje dowolną liczbę argumentów `int` lub `float`
# 3. Jeżeli nie podano argumentów, to funkcja powinna podnieść `ValueError` z komunikatem "Invalid argument"
# 4. Wymagania niefunkcjonalne:
#    - Użytkownik poda tylko `int` lub `float` nic innego
#    - Nie importuj żadnych bibliotek i modułów
#    - Użyj wbudowanych funkcji `sum()` i `len()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `raise ValueError('error message')`
# - `sum(...) / len(...)`
# - https://docs.python.org/3/whatsnew/3.11.html#misc
# endregion

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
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
>>> assert isfunction(mymax)

>>> mymax([1])
1

>>> mymax([0])
0

>>> mymax([1, 0, 2])
2

>>> mymax([-1, 2, 0])
2

>>> mymax([0, 0, 0])
0
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
mymax: Callable[[list[int|float]], int|float]

# endregion

# Treść zadania
# 1. Zaimplementuj własne rozwiązanie wbudowanej funkcji `max()`
# 2. Zdefiniuj funkcję `mymax` z parametrami:
#    parametr `iterable: list[int|float]`
#    return `int|float`
# 3. Nie waliduj argumentów i przyjmij, że użytkownik:
#    zawsze poda argumenty poprawnych typów
# 4. Nie używaj wbudowanej funkcji `max()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> mymax([1])
# 1
#
# >>> mymax([0])
# 0
#
# >>> mymax([1, 0, 2])
# 2
#
# >>> mymax([-1, 2, 0])
# 2
#
# >>> mymax([0, 0, 0])
# 0

# Twoje rozwiązanie
def mymax(iterable):
    ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert mymin is not Ellipsis, \
'Variable `mymin` has an invalid value; assign result of your program to it.'

>>> assert isfunction(mymin), \
'Object `mymin` must be a function'

>>> mymin([3,1,2])
1

>>> mymin([3,1,2,6,4,5])
1
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
mymin: Callable[[list[int|float]], int]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `mymin`:
#    - przyjmuje `data: list[int|float]`
#    - zwraca tuplę z najmniejszą wartością z `data`
# 2. Nie używaj wbudowanej funkcji `min()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> mymin([3,1,2])
# 1
#
# >>> mymin([3,1,2,6,4,5])
# 1

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
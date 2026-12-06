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

>>> assert myenumerate is not Ellipsis, \
'Variable `myenumerate` has an invalid value; assign result of your program to it.'

>>> assert isfunction(myenumerate), \
'Object `myenumerate` must be a function'

>>> myenumerate(['red', 'green', 'blue'])
[(0, 'red'), (1, 'green'), (2, 'blue')]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
myenumerate: Callable[[list], int]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `myenumerate`:
#    - przyjmuje `data: list`
#    - zwraca listę tupli z kolejnym numerem i wartością z `data`
# 2. Przykład:
#    - input: ['red', 'green', 'blue']
#    - output: [(0, 'red'), (1, 'green'), (2, 'blue')]
# 3. Nie używaj wbudowanej funkcji `enumerate`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> myenumerate(['red', 'green', 'blue'])
# [(0, 'red'), (1, 'green'), (2, 'blue')]

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
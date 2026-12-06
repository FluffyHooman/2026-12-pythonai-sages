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
>>> assert isfunction(run)

>>> result = run()
>>>
>>> next(result)
1
>>> next(result)
2
>>> next(result)
3
>>> next(result)
Traceback (most recent call last):
StopIteration
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable, Iterator
run: Callable[[], Iterator[int]]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `run() -> Iterator[int]`
# 2. Funkcja yielduje 1
# 3. Funkcja yielduje 2
# 4. Funkcja yielduje 3
# 5. Użyj słowa kluczowego `yield`
# 6. Użyj pętli `for`
# 7. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result = run()
#
# >>> next(result)
# 1
#
# >>> next(result)
# 2
#
# >>> next(result)
# 3
#
# >>> next(result)
# Traceback (most recent call last):
# StopIteration

# Twoje rozwiązanie
def run():
    ...

# Run Doctests
run_doctests(verbose=True)
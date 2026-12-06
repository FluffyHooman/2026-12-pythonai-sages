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
>>> assert isfunction(compute)

>>> compute(1, 2, 3)
>>> compute(1, 2, 3, func=lambda:None)

>>> compute(1, 2)
Traceback (most recent call last):
TypeError: compute() missing 1 required positional argument: 'c'

>>> compute()
Traceback (most recent call last):
TypeError: compute() missing 3 required positional arguments: 'a', 'b', and 'c'

>>> compute(1, 2, 3, lambda:None)
Traceback (most recent call last):
TypeError: compute() takes 3 positional arguments but 4 were given

>>> compute(a=1, b=2, c=3)
Traceback (most recent call last):
TypeError: compute() got some positional-only arguments passed as keyword arguments: 'a, b, c'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
compute: Callable[[int,int,int,Callable], None]

# endregion

# Treść zadania
# 1. Zrefaktoruj funkcję `compute`, która zawsze zwraca `None`
# 2. Funkcja przyjmuje argumenty:
#    - `a, b, c` - tylko pozycyjne
#    - `func` - tylko keyword
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> compute(1, 2, 3)
# >>> compute(1, 2, 3, func=lambda:None)
#
# >>> compute(1, 2)
# Traceback (most recent call last):
# TypeError: compute() missing 1 required positional argument: 'c'
#
# >>> compute()
# Traceback (most recent call last):
# TypeError: compute() missing 3 required positional arguments: 'a', 'b', and 'c'
#
# >>> compute(1, 2, 3, lambda:None)
# Traceback (most recent call last):
# TypeError: compute() takes 3 positional arguments but 4 were given
#
# >>> compute(a=1, b=2, c=3)
# Traceback (most recent call last):
# TypeError: compute() got some positional-only arguments passed as keyword arguments: 'a, b, c'

# Twoje rozwiązanie
def compute(a, b, c, func=lambda: ...):
    return None

# Run Doctests
run_doctests(verbose=True)
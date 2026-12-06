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

>>> assert is_even is not Ellipsis, \
'Variable `is_even` has an invalid value; assign result of your program to it.'

>>> assert isfunction(is_even), \
'Object `is_even` must be a function'

>>> is_even(2)
True

>>> is_even(3)
False

>>> is_even(4)
True

>>> is_even(5)
False

>>> is_even(6)
True

>>> is_even(7)
False
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
is_even: Callable[[int], bool]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `is_even`:
#    - przyjmuje `x`
#    - zwraca True/False czy `x` jest parzysty
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> is_even(1)
# False
#
# >>> is_even(2)
# True

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
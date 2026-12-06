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
>>> assert isfunction(set_position)

>>> set_position(x=1, y=2)

>>> set_position()  # doctest: +NORMALIZE_WHITESPACE
Traceback (most recent call last):
TypeError: set_position() missing 2 required keyword-only arguments: 'x' and 'y'

>>> set_position(1)
Traceback (most recent call last):
TypeError: set_position() takes 0 positional arguments but 1 was given

>>> set_position(1, 2)
Traceback (most recent call last):
TypeError: set_position() takes 0 positional arguments but 2 were given

>>> set_position(1, y=1)  # doctest: +NORMALIZE_WHITESPACE
Traceback (most recent call last):
TypeError: set_position() takes 0 positional arguments but 1 positional
argument (and 1 keyword-only argument) were given

>>> set_position(x=1, 2)
Traceback (most recent call last):
SyntaxError: positional argument follows keyword argument
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
set_position: Callable[[int,int], None]

# endregion

# Treść zadania
# 1. Zrefaktoruj funkcję `set_position`
# 2. Funkcja przyjmuje dwa argumenty `x`, `y` i zawsze zwraca `None`
# 3. Argumenty można podawać tylko nazwanie (keyword)
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> set_position(x=1, y=2)
#
# >>> set_position()
# Traceback (most recent call last):
# TypeError: set_position() missing 2 required keyword-only arguments: 'x' and 'y'
#
# >>> set_position(1)
# Traceback (most recent call last):
# TypeError: set_position() takes 0 positional arguments but 1 was given
#
# >>> set_position(1, 2)
# Traceback (most recent call last):
# TypeError: set_position() takes 0 positional arguments but 2 were given
#
# >>> set_position(1, y=1)
# Traceback (most recent call last):
# TypeError: set_position() takes 0 positional arguments but 1 positional
# argument (and 1 keyword-only argument) were given
#
# >>> set_position(x=1, 2)
# Traceback (most recent call last):
# SyntaxError: positional argument follows keyword argument

# Twoje rozwiązanie
def set_position(x, y):
    return None

# Run Doctests
run_doctests(verbose=True)
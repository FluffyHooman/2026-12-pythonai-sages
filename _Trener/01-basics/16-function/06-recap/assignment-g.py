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

>>> assert astuple is not Ellipsis, \
'Variable `astuple` has an invalid value; assign result of your program to it.'

>>> assert isfunction(astuple), \
'Object `astuple` must be a function'

>>> astuple({'a':1, 'b':2, 'c':3})
(1, 2, 3)

>>> astuple({'firstname':'Alice', 'lastname':'Apricot'})
('Alice', 'Apricot')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
astuple: Callable[[dict], tuple]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `astuple`:
#    - przyjmuje `data: dict`
#    - zwraca tuplę z wartościami z `data`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> astuple({'a':1, 'b':2, 'c':3})
# (1, 2, 3)
#
# >>> astuple({'firstname':'Alice', 'lastname':'Apricot'})
# ('Alice', 'Apricot')

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
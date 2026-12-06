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

>>> assert isfunction(typecheck), \
'Create typecheck() function'

>>> assert isfunction(typecheck(lambda: ...)), \
'typecheck() should take function as an argument'

>>> @typecheck
... def add(a, b):
...     return a + b

>>> add(1, 1)
2
>>> add(1.5, 2.5)
4.0
>>> add(-1, 1.5)
0.5

>>> add('one', 1)
Traceback (most recent call last):
TypeError: Argument "a" must be int or float
>>> add(1, 'two')
Traceback (most recent call last):
TypeError: Argument "b" must be int or float

>>> add(True, 0)
Traceback (most recent call last):
TypeError: Argument "a" must be int or float
>>> add(0, True)
Traceback (most recent call last):
TypeError: Argument "b" must be int or float
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
typecheck: Callable[[Callable], Callable]

# endregion

# Treść zadania
# 1. Zmodyfikuj dekorator `typecheck`
# 2. Dekorator ma sprawdzać typy argumentów `a` oraz `b`
# 3. Jeżeli typ `a` lub `b` nie jest `int` lub `float`
#    to podnieś wyjątek `TypeError`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> @typecheck
# ... def add(a, b):
# ...     return a + b
#
# >>> add(1, 1)
# 2
#
# >>> add(1.5, 2.5)
# 4.0
#
# >>> add('one', 1)
# Traceback (most recent call last):
# TypeError: Argument "a" must be int or float
#
# >>> add(1, 'two')
# Traceback (most recent call last):
# TypeError: Argument "b" must be int or float

# Twoje rozwiązanie
def typecheck(func):
    def wrapper(a, b):
        return func(a, b)
    return wrapper

# Run Doctests
run_doctests(verbose=True)
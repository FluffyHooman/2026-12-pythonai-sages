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

>>> from inspect import isclass, ismethod

>>> assert isclass(Range), \
'Object `Range` has an invalid type; expected: `class`.'

>>> r = Range(0, 0, 0)
>>> assert hasattr(r, '__iter__'), \
'Object `r` has an invalid attribute; expected: to have an attribute `__iter__`.'

>>> assert hasattr(r, '__next__'), \
'Object `r` has an invalid attribute; expected: to have an attribute `__next__`.'

>>> assert ismethod(r.__iter__)
>>> assert ismethod(r.__next__)

>>> for x in Range(0, 3):
...     print(x)
0
1
2

>>> for x in Range(1, 10, 2):
...     print(x)
1
3
5
7
9
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Range: type
__iter__: Callable[[object], object]
__next__: Callable[[object], int]

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zmodyfikuj klasę `Range` aby napisać własną implementację
#    wbudowanej funkcji `range(start, stop, step)`
# 2. Przyjmij, że użytkownik nigdy nie poda tylko jednego argumentu;
#    zawsze będą to dwa lub trzy argumenty
# 3. Użyj protokołu Iterator
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> for x in Range(0, 3):
# ...     print(x)
# 0
# 1
# 2
#
# >>> for x in Range(1, 10, 2):
# ...     print(x)
# 1
# 3
# 5
# 7
# 9

# Twoje rozwiązanie
@dataclass
class Range:
    start: int = 0
    stop: int = None
    step: int = 1

# Run Doctests
run_doctests(verbose=True)
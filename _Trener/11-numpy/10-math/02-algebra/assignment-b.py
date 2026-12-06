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

>>> assert result((0,0), (0,0)) is not Ellipsis, \
'Assign result to function: `euclidean_distance`'

>>> result((0,0,1,0,1), (1,1))
Traceback (most recent call last):
ValueError: Points must be in the same dimensions

>>> result((0,0,0), (0,0,0))
0.0

>>> result((0,0,0), (1,1,1))
1.7320508075688772

>>> result((0,1,0,1), (1,1,0,0))
1.4142135623730951

>>> result((0,0,1,0,1), (1,1,0,0,1))
1.7320508075688772
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type point = tuple[int,int]
result: Callable[[point, point], point]

# endregion

# Importy
from math import sqrt

# Treść zadania
# 1. Dane są dwa punkty `a: Sequence[int]` i `b: Sequence[int]`
# 2. Koordynaty są w systemie kartezjańskim
# 3. Punkty `a` i `b` są w n-wymiarowej przestrzeni
# 4. Punkty `b` i `b` muszą być w tej samej przestrzeni
# 5. Oblicz odległość między nimi wykorzystując algorytm Euklidesa
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `for n1,n2 in zip(a,b)`
# endregion

# Twoje rozwiązanie
def result(a, b):
    ...

# Run Doctests
run_doctests(verbose=True)
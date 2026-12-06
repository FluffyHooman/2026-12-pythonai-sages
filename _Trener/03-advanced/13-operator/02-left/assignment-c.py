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

>>> assert hasattr(Vector, '__matmul__'), \
'Class `Vector` has no `__matmul__` method'

>>> assert callable(Vector.__matmul__), \
'Attribute `Vector.__matmul__` is not callable; expected: callable attribute.'

>>> a = Vector(x=1, y=2)
>>> b = Vector(x=3, y=4)

>>> a @ b
Vector(x=3, y=8)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Vector: type
__matmul__: Callable[[object, object], object]

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zmodyfikuj klasę `Vector`
# 2. Przeciąż operator `@` aby zaimplementować mnożenie skalarne wektorów
# 3. Wzór: `A@B = (A1*B1, A2*B2)`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `object.__matmul__()`
# endregion

# Oczekiwany wynik
# >>> a = Vector(x=1, y=2)
# >>> b = Vector(x=3, y=4)
#
# >>> a @ b
# Vector(x=3, y=8)

# Twoje rozwiązanie
@dataclass
class Vector:
    x: int
    y: int

# Run Doctests
run_doctests(verbose=True)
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

>>> assert isclass(Calculator), \
'Object `Calculator` has an invalid type; expected: `class`.'

>>> calc = Calculator(1, 2)

>>> assert ismethod(calc.add)
>>> assert ismethod(calc.sub)
>>> assert ismethod(calc.mul)
>>> assert ismethod(calc.div)
>>> assert ismethod(calc.mean)

>>> calc.add()
3
>>> calc.sub()
-1
>>> calc.mul()
2
>>> calc.div()
0.5
>>> calc.mean()
1.5
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Calculator: type
__init__: Callable[[object, int|float, int|float], None]
add: Callable[[object], int|float]
sub: Callable[[object], int|float]
mul: Callable[[object], int|float]
div: Callable[[object], int|float]
mean: Callable[[object], int|float]

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `Calculator` z metodami:
#    - `__init__()` przyjmuje dwa argumenty `a` i `b` i ustawia je jako pola
#    - `add()` która zwraca sumę `a` i `b`
#    - `sub()` która zwraca różnicę `a` i `b`
#    - `mul()` która zwraca iloczyn `a` i `b`
#    - `div()` która zwraca iloraz `a` i `b`
#    - `mean()` która zwraca średnią arytmetyczną `a` i `b`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> calc = Calculator(1, 2)
#
# >>> calc.add()
# 3
#
# >>> calc.sub()
# -1
#
# >>> calc.mul()
# 2
#
# >>> calc.div()
# 0.5
#
# >>> calc.mean()
# 1.5

# Twoje rozwiązanie
class Calculator:
    ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert echo is not Ellipsis, \
'Variable `echo` has an invalid value; assign result of your program to it.'

>>> assert isfunction(echo), \
'Object `echo` must be a function'

>>> echo()
{'a': 1, 'b': 2}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
echo: Callable[[], dict[str,int]]

# endregion

# Treść zadania
# 1. Zmodyfikuj funkcję `echo` z lokalnymi zmiennymi `a=1` i `b=2`
# 2. Zwróć `dict` z nazwami zmiennych i ich wartościami,
#    przykład: {'a': 1, 'b': 2}
# 3. Użyj funkcji wbudowanej `locals()`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> echo()
# {'a': 1, 'b': 2}

# Twoje rozwiązanie
def echo():
    a = 1
    b = 2
    return ...

# Run Doctests
run_doctests(verbose=True)
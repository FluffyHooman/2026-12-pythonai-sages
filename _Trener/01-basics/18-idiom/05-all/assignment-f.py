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
>>> assert isfunction(myall)

>>> myall()
Traceback (most recent call last):
TypeError: myall() missing 1 required positional argument: 'iterable'

>>> myall([])
True

>>> myall([True])
True

>>> myall([False])
False

>>> myall([True, False, True])
False

>>> myall([True, True, True])
True

>>> myall([False, False, False])
False
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
myall: Callable[[list[bool]], bool]

# endregion

# Treść zadania
# 1. Zaimplementuj własne rozwiązanie wbudowanej funkcji `all()`
# 2. Zdefiniuj funkcję `myall` z parametrami:
#    parametr `iterable: list[bool]`
#    return `bool`
# 3. Nie waliduj argumentów i przyjmij, że użytkownik:
#    zawsze poda argumenty poprawnych typów
# 4. Nie używaj wbudowanej funkcji `all()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> myall()
# Traceback (most recent call last):
# TypeError: myall() missing 1 required positional argument: 'iterable'
#
# >>> myall([])
# True
#
# >>> myall([True])
# True
#
# >>> myall([False])
# False
#
# >>> myall([True, False, True])
# False
#
# >>> myall([True, True, True])
# True
#
# >>> myall([False, False, False])
# False

# Twoje rozwiązanie
def myall(iterable):
    ...

# Run Doctests
run_doctests(verbose=True)
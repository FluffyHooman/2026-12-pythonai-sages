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
>>> assert isfunction(myany)

>>> myany()
Traceback (most recent call last):
TypeError: myany() missing 1 required positional argument: 'iterable'

>>> myany([])
False

>>> myany([True])
True

>>> myany([False])
False

>>> myany([True, False, True])
True

>>> myany([True, True, True])
True

>>> myany([False, False, False])
False
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
myany: Callable[[list[bool]], bool]

# endregion

# Treść zadania
# 1. Zaimplementuj własne rozwiązanie wbudowanej funkcji `any()`
# 2. Zdefiniuj funkcję `myany` z parametrami:
#    parametr `iterable: list[bool]`
#    return `bool`
# 3. Nie waliduj argumentów i przyjmij, że użytkownik:
#    zawsze poda argumenty poprawnych typów
# 4. Nie używaj wbudowanej funkcji `any()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> myany()
# Traceback (most recent call last):
# TypeError: myany() missing 1 required positional argument: 'iterable'
#
# >>> myany([])
# False
#
# >>> myany([True])
# True
#
# >>> myany([False])
# False
#
# >>> myany([True, False, True])
# True
#
# >>> myany([True, True, True])
# True
#
# >>> myany([False, False, False])
# False

# Twoje rozwiązanie
def myany(iterable):
    ...

# Run Doctests
run_doctests(verbose=True)
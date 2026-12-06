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
>>> assert isfunction(myrange)

>>> from pprint import pprint

>>> result = myrange(0, 10, 2)
>>> list(result)
[0, 2, 4, 6, 8]

>>> result = myrange(0, 5)
>>> list(result)
[0, 1, 2, 3, 4]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
myrange: Callable[[int,int,int], list[int]]

# endregion

# Treść zadania
# 1. Zaimplementuj własne rozwiązanie wbudowanej funkcji `range()`
# 2. Zdefiniuj funkcję `myrange` z parametrami:
#    - parameter `start: int`
#    - parameter `stop: int`
#    - parameter `step: int`
# 3. Nie waliduj argumentów i przyjmij, że użytkownik:
#    - zawsze poda argumenty poprawnych typów
#    - nigdy nie poda tylko jednego argumentu
#    - argumenty będą nieujemne
# 4. Nie używaj wbudowanej funkcji `range()`
# 5. Użyj słowa kluczowego `yield`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - https://github.com/python/cpython/blob/main/Objects/rangeobject.c
# endregion

# Oczekiwany wynik
# >>> list(myrange(0, 10, 2))
# [0, 2, 4, 6, 8]
#
# >>> list(myrange(0, 5))
# [0, 1, 2, 3, 4]

# Twoje rozwiązanie
def myrange(start=0, stop=None, step=1):
    ...

# Run Doctests
run_doctests(verbose=True)
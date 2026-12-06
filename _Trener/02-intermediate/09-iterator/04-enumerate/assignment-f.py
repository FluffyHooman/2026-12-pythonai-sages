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
>>> assert isfunction(myenumerate)

>>> result = myenumerate(['January', 'February', 'March'])
>>> list(result)
[(0, 'January'), (1, 'February'), (2, 'March')]

>>> result = myenumerate(['January', 'February', 'March'], start=1)
>>> list(result)
[(1, 'January'), (2, 'February'), (3, 'March')]

>>> result = myenumerate(['January', 'February', 'March'], start=1)
>>> dict(result)
{1: 'January', 2: 'February', 3: 'March'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
myenumerate: Callable[[tuple|list, int], list[tuple]]

# endregion

# Treść zadania
# 1. Zaimplementuj własne rozwiązanie wbudowanej funkcji `enumerate()`
# 2. Zdefiniuj funkcję `myenumerate` z parametrami:
#    - parametr `iterable: list | tuple`
#    - parametr `start: int`
# 3. Nie waliduj argumentów i przyjmij, że użytkownik:
#    - zawsze poda argumenty poprawnych typów
#    - długość iterable będzie większa od 0
# 4. Nie używaj wbudowanej funkcji `enumerate()`
# 5. Użyj słowa kluczowego `yield`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - https://github.com/python/cpython/blob/main/Objects/enumobject.c
# - `range()`
# - `len()`
# - `list.append()`
# endregion

# Oczekiwany wynik
# >>> list(myenumerate(['January', 'February', 'March']))
# [(0, 'January'), (1, 'February'), (2, 'March')]
#
# >>> list(myenumerate(['January', 'February', 'March'], start=1))
# [(1, 'January'), (2, 'February'), (3, 'March')]
#
# >>> dict(myenumerate(['January', 'February', 'March'], start=1))
# {1: 'January', 2: 'February', 3: 'March'}

# Twoje rozwiązanie
def myenumerate(iterable, start=0):
    ...

# Run Doctests
run_doctests(verbose=True)
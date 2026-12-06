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

>>> assert myzip is not Ellipsis, \
'Variable `myzip` has an invalid value; assign result of your program to it.'

>>> assert isfunction(myzip), \
'Object `myzip` must be a function'

>>> firstnames = ['Alice', 'Bob', 'Carol']
>>> lastnames = ['Apricorn', 'Blackthorn', 'Corn']
>>> myzip(firstnames, lastnames)
[('Alice', 'Apricorn'), ('Bob', 'Blackthorn'), ('Carol', 'Corn')]

>>> firstnames = ['Alice', 'Bob', 'Carol']
>>> lastnames = ['Apricorn', 'Blackthorn']
>>> myzip(firstnames, lastnames)
[('Alice', 'Apricorn'), ('Bob', 'Blackthorn')]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
myzip: Callable[[list], int]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `myzip`:
#    - przyjmuje `data: list`
#    - paruje elementy `a` z elementami z `b` w formie `list[tuple]`
#    - pierwszy z `a` ma być sparowany z pierwszym z `b`, itd.
#    - zbierz tyle par ile bło wartości w najkrótszej liście
# 2. Przykład:
#    - input: ['Alice', 'Bob'] i ['Apricorn', 'Blackthorn']
#    - output: [('Alice', 'Apricorn'), ('Bob', 'Blackthorn')]
# 3. Nie używaj wbudowanej funkcji `zip`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> firstnames = ['Alice', 'Bob', 'Carol']
# >>> lastnames = ['Apricorn', 'Blackthorn', 'Corn']
# >>> myzip(firstnames, lastnames)
# [('Alice', 'Apricorn'), ('Bob', 'Blackthorn'), ('Carol', 'Corn')]
#
# >>> firstnames = ['Alice', 'Bob', 'Carol']
# >>> lastnames = ['Apricorn', 'Blackthorn']
# >>> myzip(firstnames, lastnames)
# [('Alice', 'Apricorn'), ('Bob', 'Blackthorn')]

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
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

>>> result = File(size=1024*MEGABYTE)

>>> format(result, 'b')
'8589934592 b'

>>> format(result, 'kB')
'1048576 kB'

>>> format(result, 'MB')
'1024 MB'

>>> format(result, 'GB')
'1 GB'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
__format__: Callable[[object, str], str]

# endregion

# Treść zadania
# 1. Przeciąż `format()`
# 2. Ma konwertować jednostki rozmiaru: bity, kilobajty, megabajty, gigabajty
# 3. Wynik zaokrąglij do pełnej liczby całkowitej
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - 1 km = 1000 m
# - 1 m = 100 cm
# endregion

# Dane wejściowe
BIT = 1
BYTE = BIT * 8
KILOBYTE = BYTE * 1024
MEGABYTE = KILOBYTE * 1024
GIGABYTE = MEGABYTE * 1024

# Oczekiwany wynik
# >>> format(result, 'b')
# '8589934592 b'
#
# >>> format(result, 'kB')
# '1048576 kB'
#
# >>> format(result, 'MB')
# '1024 MB'
#
# >>> format(result, 'GB')
# '1 GB'

# Twoje rozwiązanie
class File:
    def __init__(self, size):
        self.size = size

    def __format__(self, unit):
        size = self.size
        return f'{size:.0f} {unit}'

# Run Doctests
run_doctests(verbose=True)
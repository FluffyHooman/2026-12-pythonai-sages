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

>>> result = Distance(meters=1337)
>>> format(result, 'km')
'1.3 km'
>>> format(result, 'cm')
'133700.0 cm'
>>> format(result, 'm')
'1337.0 m'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
__format__: Callable[[object, str], str]

# endregion

# Treść zadania
# 1. Przeciąż `format()`
# 2. Ma konwertować jednostki długości: km, cm, m
# 3. Wynik zaokrąglij do jednego miejsca po przecinku
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - 1 km = 1000 m
# - 1 m = 100 cm
# endregion

# Dane wejściowe
METER = 1
CENTIMETER = METER * 0.01
KILOMETER = METER * 1000

# Oczekiwany wynik
# >>> format(result, 'km')
# '1.3 km'
#
# >>> format(result, 'cm')
# '133700.0 cm'
#
# >>> format(result, 'm')
# '1337.0 m'

# Twoje rozwiązanie
class Distance:
    def __init__(self, meters):
        self.meters = meters

# Run Doctests
run_doctests(verbose=True)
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

>>> from pprint import pprint

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is float, \
'Variable `result` has an invalid type; expected: `float`.'

>>> result = round(result, 1)
>>> pprint(result)
120.7
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: float

# endregion

# Treść zadania
# 1. Ograniczenie prędkości wynosi 75 MPH (mile na godzinę)
# 2. Zdefiniuj zmienną `result` z wartością w kilometrach na godzinę (kph)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
SECOND = 1
MINUTE = 60 * SECOND
HOUR = 60 * MINUTE

m = 1
km = 1000 * m
mi = 1609.344 * m
kph = km / HOUR
mph = mi / HOUR

SPEED_LIMIT = 75 * mph

# Oczekiwany wynik
# >>> result
# 120.7

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
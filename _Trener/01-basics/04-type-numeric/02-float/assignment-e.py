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

>>> assert altitude_m is not Ellipsis, \
'Variable `altitude_m` has an invalid value; assign result of your program to it.'

>>> assert altitude_ft is not Ellipsis, \
'Variable `altitude_ft` has an invalid value; assign result of your program to it.'

>>> assert type(altitude_m) is float, \
'Variable `altitude_m` has an invalid type; expected: `float`.'

>>> assert type(altitude_ft) is float, \
'Variable `altitude_ft` has an invalid type; expected: `float`.'

>>> result = round(altitude_m, 1)
>>> pprint(result)
10000.0

>>> result = round(altitude_ft, 1)
>>> pprint(result)
32808.4
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
altitude_m: float
altitude_ft: float

# endregion

# Treść zadania
# 1. Wysokość lotu samolotem wynosi 10 km
# 2. Przelicz je na metry (m) w systemie metrycznym (układ SI)
# 3. Przelicz je na stopy (ft) w systemie imperialnym (US)
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
m = 1
km = 1000 * m
ft = 0.3048 * m

ALTITUDE = 10*km

# Oczekiwany wynik
# >>> result_m
# 10000.0
#
# >>> result_ft
# 32808.4

# Twoje rozwiązanie
altitude_m = ...
altitude_ft = ...

# Run Doctests
run_doctests(verbose=True)
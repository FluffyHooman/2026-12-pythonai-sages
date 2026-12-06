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

>>> assert volume_floz is not Ellipsis, \
'Variable `volume_floz` has an invalid value; assign result of your program to it.'

>>> assert volume_l is not Ellipsis, \
'Variable `volume_l` has an invalid value; assign result of your program to it.'

>>> assert type(volume_floz) is float, \
'Variable `volume_floz` has an invalid type; expected: `float`.'

>>> assert type(volume_l) is float, \
'Variable `volume_l` has an invalid type; expected: `float`.'

>>> result = round(volume_floz, 1)
>>> pprint(result)
16.9

>>> result = round(volume_l, 1)
>>> pprint(result)
0.5
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
volume_l: float
volume_floz: float

# endregion

# Treść zadania
# 1. Objętość butelki wynosi 500 mililitrów
# 2. Przelicz je na litry (liter) w systemie metrycznym (układ SI)
# 3. Przelicz je na uncje płynu (floz) w systemie imperialnym (US)
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
liter = 1
milliliter = 0.001 * liter
floz = 0.02957344 * liter

VOLUME = 500 * milliliter

# Oczekiwany wynik
# >>> result_floz
# 16.9
#
# >>> result_l
# 0.5

# Twoje rozwiązanie
volume_l = ...
volume_floz = ...

# Run Doctests
run_doctests(verbose=True)
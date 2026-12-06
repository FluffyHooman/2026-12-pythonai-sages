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

# Referencje
# Kármán line (100 km) - boundary between planet's atmosphere and space

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> assert karman_line_earth is not Ellipsis, \
'Variable `karman_line_earth` has an invalid value; assign result of your program to it.'

>>> assert karman_line_mars is not Ellipsis, \
'Variable `karman_line_mars` has an invalid value; assign result of your program to it.'

>>> assert karman_line_venus is not Ellipsis, \
'Variable `karman_line_venus` has an invalid value; assign result of your program to it.'

>>> assert type(karman_line_earth) is int, \
'Variable `karman_line_earth` has an invalid type; expected: `int`.'

>>> assert type(karman_line_mars) is int, \
'Variable `karman_line_mars` has an invalid type; expected: `int`.'

>>> assert type(karman_line_venus) is int, \
'Variable `karman_line_venus` has an invalid type; expected: `int`.'

>>> assert karman_line_earth == 100, \
'Variable `karman_line_earth` has an invalid value; expected: `100`.'

>>> assert karman_line_mars == 80, \
'Variable `karman_line_mars` has an invalid value; expected: `80`.'

>>> assert karman_line_venus == 250, \
'Variable `karman_line_venus` has an invalid value; expected: `250`.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
karman_line_earth: int
karman_line_mars: int
karman_line_venus: int

# endregion

# Treść zadania
# 1. Oblicz wysokości w kilometrach:
#    - Linia Kármána Ziemia: 100_000 m
#    - Linia Kármána Mars: 80_000 m
#    - Linia Kármána Wenus: 250_000 m
# 2. Użyj operatora floordiv (`//`)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `//` - floordiv
# - 1 km = 1000 m
# endregion

# Dane wejściowe
m = 1
km = 1000 * m

KARMAN_LINE_EARTH = 100_000*m
KARMAN_LINE_MARS = 80_000*m
KARMAN_LINE_VENUS = 250_000*m

# Oczekiwany wynik
# >>> karman_line_earth
# 100
#
# >>> karman_line_mars
# 80
#
# >>> karman_line_venus
# 250

# Twoje rozwiązanie
karman_line_earth = ...
karman_line_mars = ...
karman_line_venus = ...

# Run Doctests
run_doctests(verbose=True)
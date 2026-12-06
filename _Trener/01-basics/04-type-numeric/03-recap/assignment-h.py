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

>>> assert emu is not Ellipsis, \
'Variable `emu` has an invalid value; assign result of your program to it.'

>>> assert orlan is not Ellipsis, \
'Variable `orlan` has an invalid value; assign result of your program to it.'

>>> assert type(emu) is float, \
'Variable `emu` has an invalid type; expected: `float`.'

>>> assert type(orlan) is float, \
'Variable `orlan` has an invalid type; expected: `float`.'

>>> round(emu, 1)
296.5

>>> round(orlan, 1)
400.0
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
emu: float
orlan: float

# endregion

# Treść zadania
# 1. Ciśnienie operacyjne skafandra kosmicznego EMU (NASA): 4.3 PSI
# 2. Ciśnienie operacyjne skafandra kosmicznego ORLAN (Roscosmos): 40 kPa
# 3. Oblicz ciśnienie operacyjne skafandra EMU w hPa
# 4. Oblicz ciśnienie operacyjne skafandra Orlan w hPa
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
Pa = 1
hPa = 100 * Pa
kPa = 1000 * Pa
psi = 6894.757 * Pa

# Oczekiwany wynik
# >>> round(emu, 1)
# 296.5
#
# >>> round(orlan, 1)
# 400.0

# Twoje rozwiązanie
emu = ...
orlan = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert ata is not Ellipsis, \
'Variable `ata` has an invalid value; assign result of your program to it.'

>>> assert type(ata) is float, \
'Variable `ata` has an invalid type; expected: `float`.'

>>> assert pO2 is not Ellipsis, \
'Variable `pO2` has an invalid value; assign result of your program to it.'

>>> assert type(pO2) is float, \
'Variable `pO2` has an invalid type; expected: `float`.'

>>> ata
101325.0
>>> round(pO2, 1)
212.2
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
ata: float
pO2: float

# endregion

# Treść zadania
# 1. Ciśnienie w Międzynarodowej Standardowej Atmosfera (ISA)
#    na poziomie morza wynosi: 1 ata = 1013.25 hPa
# 2. Oblicz `pO2` - ciśnienie parcjalne tlenu na poziomie morza w hPa
# 3. Aby policzyć ciśnienie parcjalne skorzystaj z proporcji
#    100% --- 1013.25 hPa
#    20.946% --- ? hPa
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - 1 hPa = 100 Pa
# - 1 kPa = 1000 Pa
# - 1 ata = 1013.25 hPa
# - ISA - International Standard Atmosphere
# - Nitrogen 78.084%
# - Oxygen 20.946%
# - Argon 0.9340%
# - Carbon Dioxide 0.0407%
# - Others 0.001%
# endregion

# Dane wejściowe
PERCENT = 100
N2 = 78.084 / PERCENT
O2 = 20.946 / PERCENT
Ar = 0.9340 / PERCENT
CO2 = 0.0407 / PERCENT
Others = 0.001 / PERCENT

Pa = 1
hPa = 100 * Pa
kPa = 1000 * Pa

# Oczekiwany wynik
# >>> ata
# 101325.0
#
# >>> round(pO2, 1)
# 212.2

# Twoje rozwiązanie
ata = ...
pO2 = ...

# Run Doctests
run_doctests(verbose=True)
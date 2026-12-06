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

>>> assert gradient is not Ellipsis, \
'Variable `gradient` has an invalid value; assign result of your program to it.'

>>> assert type(gradient) is float, \
'Variable `gradient` has an invalid type; expected: `float`.'

>>> assert altitude is not Ellipsis, \
'Variable `altitude` has an invalid value; assign result of your program to it.'

>>> assert type(altitude) is float, \
'Variable `altitude` has an invalid type; expected: `float`.'

>>> pO2
21223.5345
>>> gradient
11.3
>>> round(altitude/m, 2)
7088.63
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
gradient: float
altitude: float

# endregion

# Treść zadania
# 1. Na jakiej wysokości nad poziomem morza panuje ciśnienie
#    równe ciśnieniu parcjalnemu tlenu?
# 2. Wypisz rezultat w metrach zaokrąglając do dwóch miejsc po przecinku
# 3. Aby policzyć ciśnienie parcjalne skorzystaj z proporcji
#    (100% to 1013.25 hPa, 20.946% to ile hPa?)
# 4. Wyliczona wysokość to ciśnienie atmosferyczne na poziomie morza minus
#    ciśnienie parcjalne tlenu podzielone przez gradient (11.3*Pa/m)
# 5. Zwróć uwagę na kolejność wykonywania działań
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - pressure gradient (decrease) = 11.3 Pa / 1 m
# - 1 hPa = 100 Pa
# - 1 kPa = 1000 Pa
# - 1 ata = 1013.25 hPa (ISA - International Standard Atmosphere)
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

m = 1
Pa = 1
hPa = 100 * Pa
ata = 1013.25 * hPa
pO2 = O2 * ata

# Oczekiwany wynik
# >>> pO2
# 21223.5345
#
# >>> gradient
# 11.3
#
# >>> round(altitude/m, 2)
# 7088.63

# Twoje rozwiązanie
gradient = ...
altitude = ...

# Run Doctests
run_doctests(verbose=True)
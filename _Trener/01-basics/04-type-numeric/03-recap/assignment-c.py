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
# [1] Centro de Astrobiología (CSIC-INTA).
#     Rover Environmental Monitoring Station, Mars Science Laboratory (NASA).
#     Year: 2019.
#     Retrieved: 2019-08-06.
#     URL: http://cab.inta-csic.es/rems/marsweather.html

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> assert moon_day is not Ellipsis, \
'Variable `moon_day` has an invalid value; assign result of your program to it.'

>>> assert moon_night is not Ellipsis, \
'Variable `moon_night` has an invalid value; assign result of your program to it.'

>>> assert type(moon_day) is int, \
'Variable `moon_day` has an invalid type; expected: `int`.'

>>> assert type(moon_night) is int, \
'Variable `moon_night` has an invalid type; expected: `int`.'

>>> assert moon_day == 180, \
'Variable `moon_day` has an invalid value; expected: `180`.'

>>> assert moon_night == -180, \
'Variable `moon_night` has an invalid value; expected: `-180`.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
moon_day: int
moon_night: int

# endregion

# Treść zadania
# 1. Jeden Kelwin to jeden stopień Celsiusza (1K = 1°C)
# 2. Zero Kelwina (bezwzględne) to -273.15 stopni Celsiusza
# 3. W zadaniu przyjmij równe -273°C (0K = -273°C)
# 4. Ile stopni Celsiusza wynoszą średnie temperatury powierzchni [1]:
#    - Księżyca w dzień: 453 K
#    - Księżyca w nocy: 93 K
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `-` - sub operator
# endregion

# Dane wejściowe
Celsius = 273
Kelvin = 1

MOON_DAY = 453*Kelvin
MOON_NIGHT = 93*Kelvin

# Oczekiwany wynik
# >>> moon_day
# 180
#
# >>> moon_night
# -180

# Twoje rozwiązanie
moon_day = ...
moon_night = ...

# Run Doctests
run_doctests(verbose=True)
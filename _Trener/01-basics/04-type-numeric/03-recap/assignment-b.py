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

>>> assert mars_highest is not Ellipsis, \
'Variable `mars_highest` has an invalid value; assign result of your program to it.'

>>> assert mars_lowest is not Ellipsis, \
'Variable `mars_lowest` has an invalid value; assign result of your program to it.'

>>> assert mars_lowest is not Ellipsis, \
'Variable `mars_lowest` has an invalid value; assign result of your program to it.'

>>> assert type(mars_highest) is int, \
'Variable `mars_highest` has an invalid type; expected: `int`.'

>>> assert type(mars_lowest) is int, \
'Variable `mars_lowest` has an invalid type; expected: `int`.'

>>> assert type(mars_lowest) is int, \
'Variable `mars_lowest` has an invalid type; expected: `int`.'

>>> assert mars_highest == 293, \
'Invalid value for `mars_highest`, should be 293. Check you calculation'

>>> assert mars_lowest == 120, \
'Invalid value for `mars_lowest`, should be 120. Check you calculation'

>>> assert mars_average == 210, \
'Invalid value for `mars_average`, should be 210. Check you calculation'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
mars_highest: int
mars_lowest: int
mars_average: int

# endregion

# Treść zadania
# 1. Jeden Kelwin to jeden stopień Celsiusza (1K = 1°C)
# 2. Zero stopni Celsiusza to 273.15 Kelwiny
# 3. W zadaniu przyjmij równe 273°C (0°C = 273K)
# 4. Ile Kelwinów wynoszą średnie temperatury powierzchni [1]:
#    - Mars najwyższa: 20 °C
#    - Mars najniższa: -153 °C
#    - Mars średnia: −63 °C
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `+` - add
# endregion

# Dane wejściowe
Celsius = 1
Kelvin = 273

MARS_HIGHEST = 20*Celsius
MARS_LOWEST = -153*Celsius
MARS_AVERAGE = -63*Celsius

# Oczekiwany wynik
# >>> mars_highest
# 293
#
# >>> mars_lowest
# 120
#
# >>> mars_average
# 210

# Twoje rozwiązanie
mars_highest = ...
mars_lowest = ...
mars_average = ...

# Run Doctests
run_doctests(verbose=True)
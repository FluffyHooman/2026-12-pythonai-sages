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

>>> assert type(mars_highest) is int, \
'Variable `mars_highest` has an invalid type; expected: `int`.'

>>> assert mars_highest == 20, \
'Invalid value for `mars_highest`, should be 20. Check you calculation'

>>> assert mars_lowest is not Ellipsis, \
'Variable `mars_lowest` has an invalid value; assign result of your program to it.'

>>> assert type(mars_lowest) is int, \
'Variable `mars_lowest` has an invalid type; expected: `int`.'

>>> assert mars_lowest == -153, \
'Invalid value for `mars_lowest`, should be -153. Check you calculation'

>>> assert mars_lowest is not Ellipsis, \
'Variable `mars_lowest` has an invalid value; assign result of your program to it.'

>>> assert type(mars_lowest) is int, \
'Variable `mars_lowest` has an invalid type; expected: `int`.'

>>> assert mars_average == -63, \
'Invalid value for `mars_average`, should be -63. Check you calculation'

>>> assert moon_day is not Ellipsis, \
'Variable `moon_day` has an invalid value; assign result of your program to it.'

>>> assert type(moon_day) is int, \
'Variable `moon_day` has an invalid type; expected: `int`.'

>>> assert moon_day == 453, \
'Variable `moon_day` has an invalid value; expected: `453`.'

>>> assert moon_night is not Ellipsis, \
'Variable `moon_night` has an invalid value; assign result of your program to it.'

>>> assert type(moon_night) is int, \
'Variable `moon_night` has an invalid type; expected: `int`.'

>>> assert moon_night == 93, \
'Variable `moon_night` has an invalid value; expected: `93`.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
mars_highest: int
mars_lowest: int
mars_average: int
moon_day: int
moon_night: int

# endregion

# Treść zadania
# 1. Zdefiniuj `mars_highest`: 20 °C
# 2. Zdefiniuj `mars_lowest`: -153 °C
# 3. Zdefiniuj `mars_average`: −63 °C
# 4. Zdefiniuj `moon_day`: 453 K
# 5. Zdefiniuj `moon_night`: 93 K
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `*` - mul operator
# endregion

# Dane wejściowe
C = 1
K = 1

# Oczekiwany wynik
# >>> mars_lowest
# -153
#
# >>> mars_average
# -63
#
# >>> moon_day
# 453
#
# >>> moon_night
# 93

# Twoje rozwiązanie
mars_highest = ...
mars_lowest = ...
mars_average = ...
moon_day = ...
moon_night = ...

# Run Doctests
run_doctests(verbose=True)
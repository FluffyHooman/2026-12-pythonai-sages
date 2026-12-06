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
# USAF - United States Air Force
# IAF - International Astronautical Federation
# Kármán line (100 km) - boundary between Earth's atmosphere and space
# Armstrong limit (19 km) - altitude above which atmospheric pressure is
#     sufficiently low that water boils at the temperature of the human body

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> assert armstrong_limit is not Ellipsis, \
'Variable `armstrong_limit` has an invalid value; assign result of your program to it.'

>>> assert stratosphere is not Ellipsis, \
'Variable `stratosphere` has an invalid value; assign result of your program to it.'

>>> assert usaf_space is not Ellipsis, \
'Variable `usaf_space` has an invalid value; assign result of your program to it.'

>>> assert iaf_space is not Ellipsis, \
'Variable `iaf_space` has an invalid value; assign result of your program to it.'

>>> assert type(armstrong_limit) is int, \
'Variable `armstrong_limit` has an invalid type; expected: `int`.'

>>> assert type(stratosphere) is int, \
'Variable `stratosphere` has an invalid type; expected: `int`.'

>>> assert type(usaf_space) is int, \
'Variable `usaf_space` has an invalid type; expected: `int`.'

>>> assert type(iaf_space) is int, \
'Variable `iaf_space` has an invalid type; expected: `int`.'

>>> assert armstrong_limit == 19_000, \
'Invalid value for `armstrong_limit`. Check you calculation'

>>> assert stratosphere == 20_000, \
'Invalid value for `stratosphere`. Check you calculation'

>>> assert usaf_space == 80_000, \
'Invalid value for `usaf_space`. Check you calculation'

>>> assert iaf_space == 100_000, \
'Invalid value for `iaf_space`. Check you calculation'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
armstrong_limit: int
stratosphere: int
usaf_space: int
iaf_space: int

# endregion

# Treść zadania
# 1. Oblicz wysokości w metrach:
#    - Linia Armstronga: 19 km
#    - Stratosfera: 20 km
#    - Granica kosmosu wg. USAF: 80 km
#    - Granica kosmosu wg. IAF 100 km
# 2. Użyj operatora mul (`*`)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `*` - mul
# - 1 km = 1000 m
# endregion

# Dane wejściowe
m = 1
km = 1000 * m

ARMSTRONG_LIMIT = 19
STRATOSPHERE = 20
USAF_SPACE = 80
IAF_SPACE = 100

# Oczekiwany wynik
# >>> armstrong_limit
# 19_000
#
# >>> stratosphere
# 20_000
#
# >>> usaf_space
# 80_000
#
# >>> iaf_space
# 100_000

# Twoje rozwiązanie
armstrong_limit = ...
stratosphere = ...
usaf_space = ...
iaf_space = ...

# Run Doctests
run_doctests(verbose=True)
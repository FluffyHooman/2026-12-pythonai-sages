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

>>> assert bandwidth is not Ellipsis, \
'Variable `bandwidth` has an invalid value; assign result of your program to it.'

>>> assert size is not Ellipsis, \
'Variable `size` has an invalid value; assign result of your program to it.'

>>> assert duration is not Ellipsis, \
'Variable `duration` has an invalid value; assign result of your program to it.'

>>> assert type(bandwidth) is int, \
'Variable `bandwidth` has an invalid type; expected: `int`.'

>>> assert type(size) is int, \
'Variable `size` has an invalid type; expected: `int`.'

>>> assert type(duration) is int, \
'Variable `duration` has an invalid type; expected: `int`.'

>>> assert bandwidth == 104_857_600, \
'Variable `bandwidth` has an invalid value; expected: `104_857_600`.'

>>> assert size == 838_860_800, \
'Variable `size` has an invalid value; expected: `838_860_800`.'

>>> assert duration == 8, \
'Variable `duration` has an invalid value; expected: `8`.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
bandwidth: int
size: int
duration: int

# endregion

# Treść zadania
# 1. Mając łącze internetowe (`bandwidth`) 100 Mb/s
# 2. Ile zajmie ściągnięcie pliku (`size`) 100 MB?
# 3. Aby wyliczyć czas podziel wielkość pliku przez prędkość i rzutuj na `int`
# 4. Zdefiniuj zmienną `duration` z rozwiązaniem w sekundach
# 5. Użyj operatora floordiv (`//`)
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `*` - mul operator
# - `//` - floordiv
# - 1 Kb = 1024 b
# - 1 Mb = 1024 Kb
# - 1 B = 8 b
# - 1 KB = 1024 B
# - 1 MB = 1024 KB
# endregion

# Dane wejściowe
SECOND = 1

b = 1
kb = 1024 * b
Mb = 1024 * kb

B = 8 * b
kB = 1024 * B
MB = 1024 * kB

# Oczekiwany wynik
# >>> bandwidth
# 104_857_600
#
# >>> size
# 838_860_800
#
# >>> duration
# 8

# Twoje rozwiązanie
bandwidth = ...
size = ...
duration = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert size_kilobytes is not Ellipsis, \
'Variable `size_kilobytes` has an invalid value; assign result of your program to it.'

>>> assert size_megabits is not Ellipsis, \
'Variable `size_megabits` has an invalid value; assign result of your program to it.'

>>> assert type(size_kilobytes) is int, \
'Variable `size_kilobytes` has an invalid type; expected: `int`.'

>>> assert type(size_megabits) is int, \
'Variable `size_megabits` has an invalid type; expected: `int`.'

>>> assert size_kilobytes == 102_400, \
'Invalid value for `size_kilobytes`. Check you calculation'

>>> assert size_megabits == 800, \
'Invalid value for `size_megabits`. Check you calculation'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
size_kilobytes: int
size_megabits: int

# endregion

# Treść zadania
# 1. Wielkość pliku `SIZE` to 100 megabajtów [MB]
# 2. Zdefiniuj zmienną `size_kilobytes` z rozmiarem `SIZE` w kilobajtach [kB]
# 3. Zdefiniuj zmienną `size_megabits` z rozmiarem `SIZE` w megabitach [Mb]
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `//` - floordiv
# - 1 Kb = 1024 b
# - 1 Mb = 1024 Kb
# - 1 B = 8 b
# - 1 KB = 1024 B
# - 1 MB = 1024 KB
# endregion

# Dane wejściowe
b = 1
kb = 1024 * b
Mb = 1024 * kb

B = 8 * b
kB = 1024 * B
MB = 1024 * kB

SIZE = 100 * MB

# Oczekiwany wynik
# >>> size_kilobytes
# 102_400
#
# >>> size_megabits
# 800

# Twoje rozwiązanie
size_kilobytes = ...
size_megabits = ...

# Run Doctests
run_doctests(verbose=True)
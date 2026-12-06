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

>>> assert size_bits is not Ellipsis, \
'Variable `size_bits` has an invalid value; assign result of your program to it.'

>>> assert size_kilobits is not Ellipsis, \
'Variable `size_kilobits` has an invalid value; assign result of your program to it.'

>>> assert size_megabits is not Ellipsis, \
'Variable `size_megabits` has an invalid value; assign result of your program to it.'

>>> assert type(size_bits) is int, \
'Variable `size_bits` has an invalid type; expected: `int`.'

>>> assert type(size_kilobits) is int, \
'Variable `size_kilobits` has an invalid type; expected: `int`.'

>>> assert type(size_megabits) is int, \
'Variable `size_megabits` has an invalid type; expected: `int`.'

>>> assert size_bits == 1_401_946_112, \
'Invalid value for `size_bits`. Check you calculation'

>>> assert size_kilobits == 1_369_088, \
'Invalid value for `size_kilobits`. Check you calculation'

>>> assert size_megabits == 1337, \
'Invalid value for `size_megabits`. Check you calculation'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
size_bits: int
size_kilobits: int
size_megabits: int

# endregion

# Treść zadania
# 1. Wielkość pliku `SIZE` to 1337 megabits [Mb]
# 2. Zdefiniuj zmienną `size_bits` z rozmiarem `SIZE` w bitach [b]
# 3. Zdefiniuj zmienną `size_kilobits` z rozmiarem `SIZE` w kilobitach [kb]
# 4. Zdefiniuj zmienną `size_megabits` z rozmiarem `SIZE` w megabitach [Mb]
# 5. Użyj operatora floordiv (`//`)
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `//` - floordiv
# - 1 kb = 1024 b
# - 1 Mb = 1024 Kb
# endregion

# Dane wejściowe
b = 1
kb = 1024 * b
Mb = 1024 * kb

SIZE = 1337 * Mb

# Oczekiwany wynik
# >>> size_bits
# 1_401_946_112
#
# >>> size_kilobits
# 1_369_088
#
# >>> size_megabits
# 1337

# Twoje rozwiązanie
size_bits = ...
size_kilobits = ...
size_megabits = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert red is not Ellipsis, \
'Variable `red` has an invalid value; assign result of your program to it.'

>>> assert green is not Ellipsis, \
'Variable `green` has an invalid value; assign result of your program to it.'

>>> assert blue is not Ellipsis, \
'Variable `blue` has an invalid value; assign result of your program to it.'

>>> assert type(red) is int, \
'Variable `red` has an invalid type; expected: `int`.'

>>> assert type(green) is int, \
'Variable `green` has an invalid type; expected: `int`.'

>>> assert type(blue) is int, \
'Variable `blue` has an invalid type; expected: `int`.'

>>> red
3
>>> green
2
>>> blue
2
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
red: int
green: int
blue: int

# endregion

# Treść zadania
# 1. Zlicz wystąpienia każdego z kolorów w `DATA`
# 2. Zdefiniuj zmienną `red` z liczbą wystąpień ciągu znaków "red" w `DATA`
# 3. Zdefiniuj zmienną `green` z liczbą wystąpień ciągu znaków "green" w `DATA`
# 4. Zdefiniuj zmienną `blue` z liczbą wystąpień ciągu znaków "blue" w `DATA`
# 5. Użyj pętli `for`
# 6. Nie używaj `list.count()`
# 7. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = ['red', 'green', 'blue', 'red', 'green', 'red', 'blue']

red = 0
green = 0
blue = 0

# Oczekiwany wynik
# >>> red
# 3
#
# >>> green
# 2
#
# >>> blue
# 2

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)
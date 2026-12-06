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

>>> from pprint import pprint

>>> assert workbreak is not Ellipsis, \
'Variable `workbreak` has an invalid value; assign result of your program to it.'

>>> assert workday is not Ellipsis, \
'Variable `workday` has an invalid value; assign result of your program to it.'

>>> assert workweek is not Ellipsis, \
'Variable `workweek` has an invalid value; assign result of your program to it.'

>>> assert workmonth is not Ellipsis, \
'Variable `workmonth` has an invalid value; assign result of your program to it.'

>>> assert type(workbreak) is int, \
'Variable `workbreak` has an invalid type; expected: `int`.'

>>> assert type(workday) is int, \
'Variable `workday` has an invalid type; expected: `int`.'

>>> assert type(workweek) is int, \
'Variable `workweek` has an invalid type; expected: `int`.'

>>> assert type(workmonth) is int, \
'Variable `workmonth` has an invalid type; expected: `int`.'

>>> pprint(workbreak)
300
>>> pprint(workday)
2400
>>> pprint(workweek)
12000
>>> pprint(workmonth)
48000
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
workbreak: int
workday: int
workweek: int
workmonth: int

# endregion

# Treść zadania
# 1. Zdefiniuj zmienną `workbreak` z wartością: 5 minut
# 2. Zdefiniuj zmienną `workday` z wartością: 8 workbreak
# 3. Zdefiniuj zmienną `workweek` z wartością: 5 workday
# 4. Zdefiniuj zmienną `workmonth` z wartością: 4 workweek
# 5. Wszystkie zmienne muszą być wyrażone w sekundach
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `*` - mul operator
# endregion

# Dane wejściowe
SECOND = 1
MINUTE = 60 * SECOND
HOUR = 60 * MINUTE
DAY = 24 * HOUR
WEEK = 7 * DAY

# Oczekiwany wynik
# >>> workbreak
# 300
#
# >>> workday
# 2400
#
# >>> workweek
# 12000
#
# >>> workmonth
# 48000

# Twoje rozwiązanie
workbreak = ...
workday = ...
workweek = ...
workmonth = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert SECOND is not Ellipsis, \
'Variable `SECOND` has an invalid value; assign result of your program to it.'

>>> assert MINUTE is not Ellipsis, \
'Variable `MINUTE` has an invalid value; assign result of your program to it.'

>>> assert HOUR is not Ellipsis, \
'Variable `HOUR` has an invalid value; assign result of your program to it.'

>>> assert DAY is not Ellipsis, \
'Variable `DAY` has an invalid value; assign result of your program to it.'

>>> assert WEEK is not Ellipsis, \
'Variable `WEEK` has an invalid value; assign result of your program to it.'

>>> assert type(SECOND) is int, \
'Variable `SECOND` has an invalid type; expected: `int`.'

>>> assert type(MINUTE) is int, \
'Variable `MINUTE` has an invalid type; expected: `int`.'

>>> assert type(HOUR) is int, \
'Variable `HOUR` has an invalid type; expected: `int`.'

>>> assert type(DAY) is int, \
'Variable `DAY` has an invalid type; expected: `int`.'

>>> assert type(WEEK) is int, \
'Variable `WEEK` has an invalid type; expected: `int`.'

>>> assert SECOND == 1, \
'Variable `SECOND` has invalid value. Check your calculation.'

>>> assert MINUTE == 60, \
'Variable `MINUTE` has invalid value. Check your calculation.'

>>> assert HOUR == 3600, \
'Variable `HOUR` has invalid value. Check your calculation.'

>>> assert DAY == 86400, \
'Variable `DAY` has invalid value. Check your calculation.'

>>> assert WEEK == 604800, \
'Variable `WEEK` has invalid value. Check your calculation.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
SECOND: int
MINUTE: int
HOUR: int
DAY: int
WEEK: int

# endregion

# Treść zadania
# 1. Zdefiniuj "stałą" SECOND z wartością dla 1 sekundy
# 2. Zdefiniuj "stałą" MINUTE z wartością dla 1 minuty (60 sekund)
# 3. Zdefiniuj "stałą" HOUR z wartością dla 1 godziny (60 minut)
# 4. Zdefiniuj "stałą" DAY z wartością dla 1 dzień (24 godziny)
# 5. Zdefiniuj "stałą" WEEK z wartością dla 1 tydzień (7 dni)
# 6. Wszystkie zmienne muszą być wyrażone w sekundach
# 7. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `*` - mul operator
# endregion

# Oczekiwany wynik
# >>> SECOND
# 1
#
# >>> MINUTE
# 60
#
# >>> HOUR
# 3600
#
# >>> DAY
# 86400
#
# >>> WEEK
# 604800

# Twoje rozwiązanie
SECOND = ...
MINUTE = ...
HOUR = ...
DAY = ...
WEEK = ...

# Run Doctests
run_doctests(verbose=True)
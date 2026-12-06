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

>>> assert day is not Ellipsis, \
'Variable `day` has an invalid value; assign result of your program to it.'

>>> assert week is not Ellipsis, \
'Variable `week` has an invalid value; assign result of your program to it.'

>>> assert month is not Ellipsis, \
'Variable `month` has an invalid value; assign result of your program to it.'

>>> assert workday is not Ellipsis, \
'Variable `workday` has an invalid value; assign result of your program to it.'

>>> assert workweek is not Ellipsis, \
'Variable `workweek` has an invalid value; assign result of your program to it.'

>>> assert workmonth is not Ellipsis, \
'Variable `workmonth` has an invalid value; assign result of your program to it.'

>>> assert type(day) is int, \
'Variable `day` has an invalid type; expected: `int`.'

>>> assert type(week) is int, \
'Variable `week` has an invalid type; expected: `int`.'

>>> assert type(month) is int, \
'Variable `month` has an invalid type; expected: `int`.'

>>> assert type(workday) is int, \
'Variable `workday` has an invalid type; expected: `int`.'

>>> assert type(workweek) is int, \
'Variable `workweek` has an invalid type; expected: `int`.'

>>> assert type(workmonth) is int, \
'Variable `workmonth` has an invalid type; expected: `int`.'

>>> assert day == 86400, \
'Variable `day` has invalid value. Check your calculation.'

>>> assert week == 10080, \
'Variable `week` has invalid value. Check your calculation.'

>>> assert month == 744, \
'Variable `month` has invalid value. Check your calculation.'

>>> assert workday == 28800, \
'Variable `workday` has invalid value. Check your calculation.'

>>> assert workweek == 2400, \
'Variable `workweek` has invalid value. Check your calculation.'

>>> assert workmonth == 176, \
'Variable `workmonth` has invalid value. Check your calculation.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
day: int
week: int
month: int
workday: int
workweek: int
workmonth: int

# endregion

# Treść zadania
# 1. Zdefiniuj zmienną `day` z liczbą sekund w ciągu 24 godzin
# 2. Zdefiniuj zmienną `week` z liczbą minut w ciągu 7 dni
# 3. Zdefiniuj zmienną `month` z liczbą godzin w ciągu 31 dni
# 4. Zdefiniuj zmienną `workday` z liczbą sekund w ciągu 8 godzin
# 5. Zdefiniuj zmienną `workweek` z liczbą minut w ciągu 5 dni pracy
# 6. Zdefiniuj zmienną `workmonth` z liczbą godzin w ciągu 22 dni pracy
# 7. Użyj operatora floordiv (`//`)
# 8. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `*` - mul operator
# - `//` - floordiv
# endregion

# Dane wejściowe
SECOND = 1
MINUTE = 60 * SECOND
HOUR = 60 * MINUTE
DAY = 24 * HOUR
WEEK = 7 * DAY

# Oczekiwany wynik
# >>> day
# 86400
#
# >>> week
# 10080
#
# >>> month
# 744
#
# >>> workday
# 28800
#
# >>> workweek
# 2400
#
# >>> workmonth
# 176

# Twoje rozwiązanie
day = ...
week = ...
month = ...
workday = ...
workweek = ...
workmonth = ...

# Run Doctests
run_doctests(verbose=True)
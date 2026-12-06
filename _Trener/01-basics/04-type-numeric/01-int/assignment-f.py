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

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is int, \
'Variable `result1` has an invalid type; expected: `int`.'

>>> assert type(result2) is int, \
'Variable `result2` has an invalid type; expected: `int`.'

>>> assert type(result3) is int, \
'Variable `result3` has an invalid type; expected: `int`.'

>>> assert type(result4) is int, \
'Variable `result4` has an invalid type; expected: `int`.'

>>> assert type(result5) is int, \
'Variable `result5` has an invalid type; expected: `int`.'

>>> assert result1 == 69, \
'Variable `result1` has invalid value. Check your calculation.'

>>> assert result2 == 817, \
'Variable `result2` has invalid value. Check your calculation.'

>>> assert result3 == 10560, \
'Variable `result3` has invalid value. Check your calculation.'

>>> assert result4 == 94080, \
'Variable `result4` has invalid value. Check your calculation.'

>>> assert result5 == 1911787, \
'Variable `result5` has invalid value. Check your calculation.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: int
result2: int
result3: int
result4: int
result5: int

# endregion

# Treść zadania
# 1. Zdefiniuj zmienną `result1` z wartością: 69 sekund
# 2. Zdefiniuj zmienną `result2` z wartością: 13 minut 37 sekund
# 3. Zdefiniuj zmienną `result3` z wartością: 2 godziny 56 minut
# 4. Zdefiniuj zmienną `result4` z wartością: 1 dzień 2 godziny 8 minut
# 5. Zdefiniuj zmienną `result5` z wartością: 3 tygodnie 1 dzień 3 godziny 3 minuty 7 sekund
# 6. Wszystkie zmienne muszą być wyrażone w sekundach
# 7. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `*` - mul operator
# - `+` - add
# endregion

# Dane wejściowe
SECOND = 1
MINUTE = 60 * SECOND
HOUR = 60 * MINUTE
DAY = 24 * HOUR
WEEK = 7 * DAY

# Oczekiwany wynik
# >>> result1
# 69
#
# >>> result2
# 817
#
# >>> result3
# 10560
#
# >>> result4
# 94080
#
# >>> result5
# 1911787

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...

# Run Doctests
run_doctests(verbose=True)
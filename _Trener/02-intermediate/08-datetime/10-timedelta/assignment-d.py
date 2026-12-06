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

>>> assert type(result) is timedelta, \
'Variable `result` has an invalid type; expected: `timedelta`.'

>>> result
datetime.timedelta(days=3022, seconds=15555)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: timedelta

# endregion

# Importy
from datetime import timedelta

# Treść zadania
# 1. Między pierwszym lotem w kosmos a pierwszym krokiem na Księżycu minęło:
#    - 8 lat
#    - 3 miesięcy
#    - 8 dni
#    - 20 godzin
#    - 49 minut
#    - 15 sekund
# 2. Założenie:
#    - rok = 365.25 dni
#    - miesiąc = 30.4375 dni
# 3. Zdefiniuj `result: timedelta` reprezentujące dany okres
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
SECOND = 1
MINUTE = 60 * SECOND
HOUR = 60 * MINUTE
DAY = 24 * HOUR
MONTH = 30.4375 * DAY
YEAR = 365.25 * DAY

# Oczekiwany wynik
# >>> result
# datetime.timedelta(days=3022, seconds=15555)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
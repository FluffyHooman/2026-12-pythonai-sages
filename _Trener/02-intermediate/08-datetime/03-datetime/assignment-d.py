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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is datetime, \
'Variable `result` has an invalid type; expected: `datetime`.'

>>> print(result)
1961-04-12 06:07:00
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: datetime

# endregion

# Importy
from datetime import date, datetime, time

# Treść zadania
# 1. Pierwszy człowiek (Juri Gagarin) poleciał w kosmos
#    12 kwietnia 1961 roku o 6:07 rano z kosmodromu Bajkonur w Kazachstanie
# 2. Połącz datę i czas w obiekt `datetime` reprezentujący
#    dokładny moment startu
# 3. Użyj `datetime.combine()`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
d = date(1961, 4, 12)
t = time(6, 7)

# Oczekiwany wynik
# >>> print(result)
# 1961-04-12 06:07:00

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
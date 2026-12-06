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

>>> assert type(result) is datetime, \
'Variable `result` has an invalid type; expected: `datetime`.'

>>> result
datetime.datetime(1969, 7, 21, 2, 56, 15, 123000)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: datetime

# endregion

# Importy
from datetime import datetime

# Treść zadania
# 1. Zdefiniuj `result: datetime` z przekonwertowaną `DATA` z ISO-8601
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `datetime.fromisoformat()`
# endregion

# Dane wejściowe
DATA = '1969-07-21T02:56:15.123'

# Oczekiwany wynik
# >>> result
# datetime.datetime(1969, 7, 21, 2, 56, 15, 123000)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
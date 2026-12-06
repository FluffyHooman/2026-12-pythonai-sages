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

>>> assert type(result) is int, \
'Variable `result` has an invalid type; expected: `int`.'

>>> result
38
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: int

# endregion

# Importy
from datetime import date, datetime

# Treść zadania
# 1. Ile lat miał Neil Armstrong kiedy zrobił pierwszy krok na Księżycu?
# 2. Rezultat zaokrąglij do pełnych lat
# 3. Zwróć uwagę, że tam są dwa różne obiekty: `date` i `datetime`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DAY = 1
YEAR = 365.25 * DAY

BIRTHDATE = date(1930, 8, 5)
FIRST_STEP = datetime(1969, 7, 21, 2, 56, 15)

# Oczekiwany wynik
# >>> result
# 38

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
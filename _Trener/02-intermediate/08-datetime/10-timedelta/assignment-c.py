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

>>> assert type(result) is float, \
'Variable `result` has an invalid type; expected: `float`.'

>>> result
8.27
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: float

# endregion

# Importy
from datetime import datetime

# Treść zadania
# 1. Wylicz ile lat upłynęło między startem Gagarina
#    a pierwszym krokiem Armstronga na Księżycu
# 2. Uwzględnij założenie:
#    - rok = 365.25 dni
#    - miesiąc = 30.4375 dni
# 3. Rezultat zaokrąglij do dwóch miejsc po przecinku
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DAY = 1
YEAR = 365.25 * DAY

GAGARIN = datetime(1961, 4, 12, 6, 7)
ARMSTRONG = datetime(1969, 7, 21, 2, 56, 15)

# Oczekiwany wynik
# >>> result
# 8.27

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
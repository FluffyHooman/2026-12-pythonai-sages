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

>>> is_pesel_woman("69072101234")
False

>>> is_pesel_woman("18220812345")
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
is_pesel_woman: Callable[[str], bool]

# endregion

# Treść zadania
# 1. Napisz implementację `is_pesel_woman`:
#    - Pesel należy do kobiety, jeżeli przed ostatnia cyfra jest parzysta
#    - Nie korzystaj z regex
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
PATTERN = r'^\d{11}$'

# Oczekiwany wynik
# >>> is_pesel_woman("69072101234")
# False
#
# >>> is_pesel_woman("18220812345")
# True

# Twoje rozwiązanie
def is_pesel_woman(pesel):
    ...

# Run Doctests
run_doctests(verbose=True)
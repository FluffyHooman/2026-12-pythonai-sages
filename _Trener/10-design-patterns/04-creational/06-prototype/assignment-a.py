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

>>> date = Date(1969, 7, 21)
>>> result = date.copy()

>>> result.year
1969
>>> result.month
7
>>> result.day
21
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Date: type
copy: Callable[[object], object]

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Stwórz klasę `Date` z:
#    - `year: int`
#    - `month: int`
#    - `day: int`
#    - metodą `.copy()`
# 2. Metoda `.copy()` zwraca kolejny `Date` z tymi samymi wartościami
# 3. Nie używaj `vars(self)`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
@dataclass
class Date:
    year: int
    month: int
    day: int

# Run Doctests
run_doctests(verbose=True)
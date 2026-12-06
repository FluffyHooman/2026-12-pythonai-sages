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

>>> time = Time(2, 56, 15)
>>> result = time.copy()

>>> result.hour
2
>>> result.minute
56
>>> result.second
15
>>> result.microsecond
0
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
# 1. Stwórz klasę `Time` z:
#    - `hour: int`
#    - `minute: int`
#    - `second: int`
#    - `microsecond: int`
#    - metodą `.copy()`
# 2. Metoda `.copy()` zwraca kolejny `Time` z tymi samymi wartościami
# 3. Użyj `vars(self)`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
@dataclass
class Time:
    hour: int = 0
    minute: int = 0
    second: int = 0
    microsecond: int = 0

# Run Doctests
run_doctests(verbose=True)
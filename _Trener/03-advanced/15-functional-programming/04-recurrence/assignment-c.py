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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> result = upper(DATA)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is tuple, \
'Variable `result` has an invalid type; expected: `tuple`.'

>>> assert all(isinstance(x, str) for x in result), \
'Variable `result` has an invalid type; expected: `tuple[str, ...]`.'

>>> result
('ALICE', 'BOB', 'CAROL')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = tuple[str, ...]
type result = tuple[str, ...]
upper: Callable[[data], result]

# endregion

# Treść zadania
# 1. Używając rekurencji przekształć `DATA` na wielkie litery
# 2. Zdefiniuj funkcję `upper()` dokonującą konwersji
# 3. Zdefiniuj zmienną `result` z wynikiem
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = ('Alice', 'Bob', 'Carol')

# Oczekiwany wynik
# >>>

# Twoje rozwiązanie
def upper(data):
    ...

# Run Doctests
run_doctests(verbose=True)
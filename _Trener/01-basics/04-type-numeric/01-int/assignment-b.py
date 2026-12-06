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

>>> assert type(result) is int, \
'Variable `result` has an invalid type; expected: `int`.'

>>> assert result == 8, \
'Variable `result` has invalid value. Check your calculation.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: int

# endregion

# Treść zadania
# 1. Ile pełnych lat mieści się w okresie 3022 dni?
# 2. Zdefiniuj zmienną `result` z rozwiązaniem
# 3. Przyjmij, że rok to 365 dni
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `//` - floordiv operator
# endregion

# Dane wejściowe
PERIOD = 3022
YEAR = 365

# Oczekiwany wynik
# >>> result
# 8

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
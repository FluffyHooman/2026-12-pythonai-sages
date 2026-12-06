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

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is float for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `float`.'

>>> result
[1.11, 2.22, 3.33, 4.44]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[float]

# endregion

# Treść zadania
# 1. Zdefiniuj `result: list` z
#    zaokrąglonymi wartościami w `DATA` do 2 miejsc po przecinku
# 2. Non-functional requirements:
#    - Użyj zmiennej `DATA`
#    - Use list comprehension
#    - Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `round()`
# - `[... for ... in ...]`
# endregion

# Dane wejściowe
DATA = [1.1111, 2.2222, 3.3333, 4.4444]

# Oczekiwany wynik
# >>> result
# [1.11, 2.22, 3.33, 4.44]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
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

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> result
'Alice,Apricot,30'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Treść zadania
# 1. Zdefiniuj `result: str` ze
#    stringiem z oddzielonymi przecinkiem wartościami z `DATA`
# 2. Non-functional requirements:
#    - Użyj zmiennej `DATA`
#    - Użyj list comprehension
#    - Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `str.join()`
# - `str()`
# - `[... for ... in ...]`
# endregion

# Dane wejściowe
DATA = ['Alice', 'Apricot', 30]

# Oczekiwany wynik
# >>> result
# 'Alice,Apricot,30'

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
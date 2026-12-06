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

>>> type(result)
<class 'list'>

>>> assert all(type(x) is float for x in result)

>>> result
[1.0, 2.0, 3.0]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[float]

# endregion

# Treść zadania
# 1. Wygeneruj `result: list` z liczbami z `DATA` przekonwertowanymi do `float`
# 2. Użyj `while` i `float()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `Stop` or `Ctrl+C` kills infinite loop
# - `+=` - increment add operator
# - `<` - less than operator
# - `len()`
# - `while`
# - `list[index]`
# - `float()`
# - `list.append()`
# endregion

# Dane wejściowe
DATA = (1, 2, 3)

# Oczekiwany wynik
# >>> result
# [1.0, 2.0, 3.0]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
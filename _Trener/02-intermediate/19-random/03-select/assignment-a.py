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

>>> sorted(result)
[3, 17, 25, 27, 32, 33]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[int]

# endregion

# Importy
from random import sample, seed

# Treść zadania
# 1. Zdefiniuj `result: list[int]` z 6-oma losowymi
#    i nie powtarzającymi się liczbami całkowitymi
#    z zakresu od 1 do 49 (włącznie)
# 2. Użyj `random.sample()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
seed(0)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
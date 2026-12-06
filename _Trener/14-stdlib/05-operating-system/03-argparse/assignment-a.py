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
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: float

# endregion

# Treść zadania
# 1. Napisz parser parametrów linii poleceń
# 2. Ma przyjmować tylko `int` i `float`
# 3. Dla parametrów ma uruchomić funkcje `avg()` z listingu poniżej:
# 4. Uruchamianie `python argparse_avg.py --numbers 5 10 100 32 -90 27.5`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
def avg(*args):
    return sum(args) / len(args)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
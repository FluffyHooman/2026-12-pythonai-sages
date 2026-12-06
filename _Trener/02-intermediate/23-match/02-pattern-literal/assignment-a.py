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

>>> assert sys.version_info >= (3, 10), \
'Python has an is invalid version; expected: `3.10` or newer.'

>>> from pathlib import Path
>>> code = Path(__file__).read_text()
>>> assert 'match' + ' ' + 'color' in code
>>> assert 'case' in code
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Treść zadania
# 1. Zrefaktoruj instrukcję warunkową `if` na instrukcję `match`
# 2. Użyj literal pattern
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
color = 'r'

# Oczekiwany wynik
# >>> result
# 'red'

# Twoje rozwiązanie
if color == 'r':
    result = 'red'
elif color == 'g':
    result = 'green'
elif color == 'b':
    result = 'blue'

# Run Doctests
run_doctests(verbose=True)
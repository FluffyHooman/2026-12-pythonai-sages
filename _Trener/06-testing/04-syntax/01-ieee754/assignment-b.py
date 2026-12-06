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

>>> result
0.3
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
candy: int
cookie: int
result: float

# endregion

# Treść zadania
# 1. Zdefiniuj zmienne z cenami:
#    - cukierek (candy) = 0,10 USD
#    - ciasteczko (cookie) = 0,20 USD
# 2. Zdefiniuj `result: float` z sumą cen za ciasteczko i cukierek
# 3. Uwzględnij poprawkę na błąd precyzji wynikający z IEEE-754
# 4. W tym celu wykorzystaj typ `int`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
CENT = 1
DOLLAR = 100*CENT

# Twoje rozwiązanie
candy = ...
cookie = ...
result = ...

# Run Doctests
run_doctests(verbose=True)
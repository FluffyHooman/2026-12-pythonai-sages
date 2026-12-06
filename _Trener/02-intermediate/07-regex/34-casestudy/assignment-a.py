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

>>> is_pesel_valid('69072101234')
True

>>> is_pesel_valid('18220812345')
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
is_pesel_valid: Callable[[str], bool]

# endregion

# Importy
import re

# Treść zadania
# 1. Napisz implementację `is_pesel_valid`
#    - Walidacja Pesel za pomocą regex jest zbyt skomplikowana
#    - Użyj uproszczonego wzorca: r'^[0-9]{11}$'
#    - Ten wzorzec pozwoli na uniknięcie 80% przypadkowych błędów
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
PATTERN = r'^[0-9]{11}$'

# Oczekiwany wynik
# >>> is_pesel_valid('69072101234')
# True
#
# >>> is_pesel_valid('18220812345')
# True

# Twoje rozwiązanie
def is_pesel_valid(pesel):
    ...

# Run Doctests
run_doctests(verbose=True)
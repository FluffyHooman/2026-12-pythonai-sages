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

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> result
'zazolc gesla jazn'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Treść zadania
# 1. Przekonwertuj polskie znaki w `DATA` na ich odpowiedniki bez "ogonków"
# 2. Jeżeli litera jest w `PL` to użyj przekonwertowanej wartości jako litera
# 3. Zdefiniuj `result: str` z wynikiem
# 4. Użyj pętli `for`
# 5. Dodaj literę do `result`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
PL = {
    'ą': 'a',
    'ć': 'c',
    'ę': 'e',
    'ł': 'l',
    'ń': 'n',
    'ó': 'o',
    'ś': 's',
    'ż': 'z',
    'ź': 'z',
}

DATA = 'zażółć gęślą jaźń'

# Oczekiwany wynik
# >>> result
# 'zazolc gesla jazn'

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
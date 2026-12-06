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

>>> assert type(result) is tuple, \
'Variable `result` has an invalid type; expected: `tuple`.'

>>> from pprint import pprint
>>> pprint(result, width=79, sort_dicts=False)
('Alice', 'Apricot', 30)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: tuple[str,str,int]

# endregion

# Importy
import pickle

# Treść zadania
# 1. Zdefiniuj `result: tuple` z zdeserializowanymi danymi z `DATA`
# 2. Użyj modułu `pickle`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = (
    b'\x80\x04'
    b'\x95\x17'
    b'\x00\x00\x00\x00\x00\x00\x00'
    b'\x8c\x05Alice\x94'
    b'\x8c\x07Apricot\x94'
    b'K\x1e\x87\x94'
    b'.'
)

# Oczekiwany wynik
# >>> result
# ('Alice', 'Apricot', 30)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)
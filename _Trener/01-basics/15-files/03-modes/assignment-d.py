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

>>> assert type(result) is TextIOWrapper, \
'Variable `result` has an invalid type; expected: `TextIOWrapper`.'

>>> assert result.mode in ('r', 'rt'), \
'File `result` must be opened in read mode (text)'

>>> assert result.encoding == 'cp1250', \
'File `result` must be opened with cp1250 encoding'

>>> assert result.name == FILE, \
'File `result` must be opened with name `FILE`'

>>> result
<_io.TextIOWrapper name='_temporary.txt' mode='rt' encoding='cp1250'>

>>> from os import remove
>>> result.close()
>>> remove(FILE)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: TextIOWrapper

# endregion

# Importy
from io import TextIOWrapper

# Treść zadania
# 1. Zdefiniuj `result` z `FILE` otwartym w trybie odczytu i kodowaniu 'cp1250'
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `open()`
# endregion

# Dane wejściowe
FILE = '_temporary.txt'
open(FILE, mode='w')

# Oczekiwany wynik
# >>> result
# <_io.TextIOWrapper name='_temporary.txt' mode='rt' encoding='cp1250'>

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)